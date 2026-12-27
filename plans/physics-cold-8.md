# *Reads and Writes in Physics*, read cold: sections 6.5 to 6.8

27 December 2026 (Tom, asked whether to read them next: "yes", then "proceed"). `papers/reads-and-writes-physics.md` as
it stood at b2f4aba4, lines 1714 to 1823: the same share elsewhere, a deflection in half-slopes, a drone's attitude, and
the rapidity plateau. What stands before them was read already (`plans/physics-cold-1.md` to `plans/physics-cold-7.md`),
and §7 on is to follow. Two Claudes that had not seen the work read these lines too, one §6.5 and one the rest. My list
was made first and was not shown to them. Each point was then checked in the paper, in the runs' own plans and outputs,
or by calculation (`runs/physics-cold/eighth.py`, its parts named in brackets; `runs/physics-cold/eighth-ge.py`, marked
[Ge], on the wafer's own data). Line numbers are the paper's as it stood. There are 45 repairs. One of them touches a
ruling's words (R1502), and a wording for it is offered below. Nothing in the paper was changed by the reading. The
repairs were made the same day, below.

**In short.** Nearly every figure comes out as the runs have it. Four sentences are wrong, and not only loose. On an
absorbing surface the floor is called the exchange's breaking "squared", and by the sentence's own two formulas it is a
fifth to a twenty-seventh of that (row 1). The loss and the film are said to add "in quadrature", and they add outright
(row 2). The dip's place is said not to be moved by the film, and the film moves it more than the loss does (row 3). And
a drone's rational charts are said to have no gimbal lock because they "integrate body rates", which the locking chart
does too (row 21). Beside these, "corner" is used of three things that are not one (rows 7, 22, 23), two killed
predictions on the wafer are not told (row 5), and the flybys are marked as data where the plan says that they are a
check on a table (row 15).

## Repairs to §6.5: the same share elsewhere, and where it breaks (14)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 1743 | "Its floor is that breaking squared, ((n² − 1)/(2n²))²κ²." The breaking is (n² + 1)/n²·κ, and its square is 27, 11, 5.5 and 5.1 times the floor at n = 1.5, 2, 3.5 and 4 [2]. The missing factor is R_s/4, R_s the lossless s-reflection there; run 1 has it. | "The floor goes as that breaking's square, R_s/4 of it." |
| 2 | 1747 to 1748 | "The loss and the film's d/λ added in quadrature." Near the dip both parts are in one phase and add outright. On the wafer's tables the two together are 0.996 to 1.000 of their sum, and 1.21 to 1.40 times the root of their squares [7, Ge]. The words are the plan's; no run tested them. | "Added one to the other in the amplitude"; a dated note in `plans/abr-plan.md`. |
| 3 | 1746 to 1750 | "The place reads the material", and the film does not move it. By the run's own film the place moves 0.06° in the middle case and 0.24° at most, where the loss moves it 0.01° and 0.06°. The bare surface misses the measured place by 0.19° at worst, and with the film by 0.04° [Ge]. So most of the miss is the film. | As drafted. A wording for R1502 is offered below. |
| 4 | 1744 to 1746 | "Follows from n and κ alone to a fifth of a degree across a factor of ten in κ." It reads as a test of κ. With κ left out the miss is smaller, 0.14° at worst [Ge]. The place tests n. It is also not the angle of least R_p, which the line before speaks of, but where the phase between the two reflections crosses 90°. Against the older of the tables the worst is 0.24°. | As drafted. |
| 5 | 1744 to 1747 | That the floor would be the bare surface's within 30%, and give κ, was foretold, and both were killed at all 152 wavelengths. §1.4 wants that told. "Its depth is two to three times": a higher floor is a shallower dip; the floor just defined is a power and the figure an amplitude's; and two to three is a later comparison. The one foretold against gives 2.4 to 5.0, 2.9 in the middle. | As drafted. |
| 6 | 1746 to 1747 | "One native oxide of 4.56 nm, the same at every wavelength, accounts for it." The film was fitted to these same floors, one wavelength at a time, and came out 4.17 to 4.70 nm. Its index, 1.60, is put in, and the thickness hangs on it: 4.92 nm at 1.50, 4.34 at 1.70. What was foretold and could fail is that one thickness would do. | As drafted. |
| 7 | 1716 to 1723 | "The corner is a stationary best point." In the crossover the corner is s = 1, with half the share. On the second chart it is s = 0, which is home there, with all of it, and s = 1 is k = 3 + 2√2 [1]. One word, two places. | With h + v = 1 no second chart is needed. The crossover keeps one part, h; the best point keeps the product, 4hv, which is 4k/(1 + k)² at k = v/h [9]. Both have their corner at h = v. As drafted. |
| 8 | 1714 to 1722 | "The same share." Any quantity between 0 and 1 can be written 1/(1 + s²), by s² = 1/f − 1. The plan says that this identity could not fail; the paper does not. What could is that the collision, the load and the light each give 4k/(1 + k)². | Say so. |
| 9 | 1719 to 1723 | Shares of what is not said, and they are of different wholes. The load's is of the most the source can give, and at the match it takes half of what is given [9]. The driven circuit has a width of its own, Q. | As drafted, with "head on, onto one at rest" and "no loss in either glass". |
| 10 | 1725 to 1728 | The lens is put "on the crossover's side", and "the separation is least" at its corner. By the passage's own sorting a thing that the exchange leaves alone, and that is best at the corner, is the other side's. The lens has both. | "The lens shows both." |
| 11 | 1733 to 1735 | "The chart is the Cayley map of w(s)." It is Γ = (z − 1)/(z + 1), and on a pure reactance −1/w(x). Tangent addition is of a reactance alone. And on that a quarter-wave line is x ↦ −1/x, the quarter turn, and the exchange r ↦ 1/r only on a resistance. | As drafted. |
| 12 | 1730 to 1732 | "Is h² − v² of [1 : n], Re w(n), *Reads and Writes* §11's identities, the whole content of the −1 (its power R_s the square)." It cannot be followed: these h and v have h² + v² = 1, where two lines up h + v = 1; w is named only in §9; and *Reads and Writes* has no such phrase now. "−Γ(n)" too: the load that a glass is, is 1/n, and r₀ is Γ(1/n) with no sign put in [9]. | As drafted. |
| 13 | 1728, 1736, 1740 to 1743 | Conditions. tan θ_B = n is rational only where n is. A counted period gives a length only with the length of a tick carried in too, as §4.1 has it of the bounce. The forms in κ are the leading ones, within 5% up to κ = 0.1 and as much as 72% off at κ = 1, and t₂ is then a complex number and no direction. | As drafted. |
| 14 | 1736 to 1739 | "Nothing killed; BLS, exact fractions." BLS's first run had three killed, by its script's miscount, and was run again. "A fourth kind", where no three were named. | As drafted. |

## Repairs to §6.6: a deflection in half-slopes (6)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 15 | 1772 to 1775 | The flybys are marked [data]. The table's deflections come from fitted hyperbolas, so what is checked is that the published figures keep the law, "not a new measurement of gravity" (the plan). The split at the corner then follows and is no second test. The paper says none of it, nor that b is worked out with an Earth radius put in. | Say it; "the five that Turyshev and Toth give"; "[exact, on a published table]". |
| 16 | 1767 to 1768 | "−3.97 and −4.20 against −4." The law's own power at the same three angles, 30°, 22.5° and 15°, is −3.86; −4 is its limit at none [8]. So gold is 0.11 too steep, not 0.03, and silver 0.34. The two predictions that held, on the span and on the trend, are not told. | "Against the law's −3.86 at the same three angles"; the two in a clause. |
| 17 | 1757 to 1759 | k, m, v and b are not said, and without k, which is half of d·mv², the result does not follow. Left out: a fixed centre, one meeting for each particle, and no screening. Small angles turn on the second. | A clause for each. |
| 18 | 1754, 1769 | "Usually reached the long way." The plan names a short way, by the impulse, "as in many textbooks". And "what the half-slopes take away is the orbit's solution and the trig": the hodograph takes away the orbit, and it is Hamilton's; the half-slopes take away the trig. | "One textbook way is long; a short one, by the impulse, is as well known", and each its own part. |
| 19 | 1764 to 1767 | "0.90–1.29" is 0.89 to 1.28 (0.8946, 1.2850) [8]. "About a factor of 5000" is 4,748 for silver and 3,988 for gold [3]. "±50%" was a factor of 1.5 either way. "The paper itself" is theirs. *Reads and Writes* §13 has the first too. | As said. |
| 20 | 1762 to 1763 | π "enters only with the beam's area". It is the area of the disc round each centre, πb², whatever the beam's outline. | As said. |

## Repairs to §6.7: a drone's attitude (11)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 21 | 1798 to 1800 | "A rational chart integrating body rates has no reference frame to place a corner in." The Euler angles integrate the same body rates, and the MRPs do have a frame: on a made flight, turning it moves when they switch. What has no place to lock is a turn held as a whole matrix or quaternion and carried on by the next turn, and the exponential does that as much as the Cayley step. So it is no gain of the rational charts. | As drafted. |
| 22 | 1799 to 1800 | "Its one singular surface, the half turn, is met by the exchange." MRPs, tan(θ/4), are 1 at a half turn and have no value at a full one [4]. Nothing goes wrong at the half turn; the switch there keeps them from the full turn. The Cayley matrix has no such place at all. | As drafted. |
| 23 | 1782, 1794 | "The corner" for the half turn, and for gimbal lock. In §2 the corner is where the exchange leaves a ratio alone. The switch keeps the half turn's surface and sends each of its points to the one opposite. And pitch 90° is the Euler angles' far end, where they fail. | "The surface that the switch keeps"; "where the Euler angles fail". |
| 24 | 1797 to 1798 | "The Cayley step's result was the same at every offset to 4 × 10⁻¹⁷." By construction: the script multiplies one result by the frame afterward, and the frame cancels. No finding. | "The same whatever the frame, by construction." |
| 25 | 1796 | "Lost up to five orders." By the run's own table one near flight lost six and the largest loss of all is nearly eight, 4.8 × 10⁻¹³ to 2.7 × 10⁻⁵, on a flight whose ground truth came no nearer than 85.7° [5]. The nearness is the ground truth's, and the path integrated is the gyro's, which ends up to ten degrees off it, and may be turned from it by a fixed frame. So which flights came near is not well told. | As drafted. |
| 26 | 1800 to 1801 | "About a million times worse." Over the seven near cases it is 3,000 to 2 million. "Still inside one Cayley step's own 8.9 × 10⁻⁵": that is a whole flight of 33,348 steps, one step being off by under 10⁻⁶ at 10 rad/s [10], and on the 85.7° flight the Euler angles are twelve times worse than the Cayley steps. | As drafted. |
| 27 | 1779, 1794 | "The angle chart" is the quaternion exponential in the first paragraph and the Euler angles in the second. The first never locks. | Name each. |
| 28 | 1783 to 1786 | "9,648 steps": the shortest flight has 8,798 [10]; the plan's record has the slip too. "All four ways", and three are named. "The chart is 1,380 to 43,305 times below the sensor" is the Cayley step's; the MRPs are ten orders below. And the gyro's error is that of the angle of turn alone, at the end, which is the least it can be. §13.2's row has the same slip. | As said. |
| 29 | 1783 to 1786 | It is not said why the Cayley step is off: it turns by twice the angle whose tangent is half the step, and the exponential by the step. For a rate held even the exponential is exact, so the Cayley step buys its missing calls with that error. | One sentence. |
| 30 | 1779 to 1781, 1788 to 1791 | "A drone holds its orientation by integrating its gyro": in part. a, A and MRP are not said. "Untested" of gimbal lock, which the next paragraph tests. "The package" (§2, "h, v and 1") is not a word of that passage. | As said; "left for the second run"; drop "the package". |
| 31 | 3917 on | "Code and data" has nothing for §6.7 or §6.8. | Add DRN and RAP, and `runs/physics-cold/eighth.py`. |

## Repairs to §6.8: the rapidity plateau (9)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 32 | 1808 to 1809 | "Each rational on it." The turn's is not: 1/√(hv), a root [6], as the plan says. §2's turn has 1/(h² + v²) on *its* chord, which is a slope's and not a cosine's. | "The first and the last rational on it; the turn's has a root, since this is the cosine's chord and not the slope's." |
| 33 | 1813 | "The plateau stops where the beams' energy runs out." Not shown. The density falls at η of 4.5 to 5.9, and the beams stand at 8.6 and 9.0. The one test here that ties the fall to the beams is the one killed four lines on. | "The plateau stops, and the weight does not. That the beams' energy sets where is the known account, and the test of it here was killed." |
| 34 | 1821 to 1822 | "The detector's polar direction is filled evenly under boosts": only over \|η\| ≤ 2, only to 7 to 14%, and flat in η is even under boosts only for particles with no mass. The dip in the middle is the masses', by the plan, and is not told. | As said. |
| 35 | 1816 to 1820 | Limiting fragmentation. Which energy is over which is not said. The four ratios are 1.02, 1.06, 1.10 and 1.15, and one of them killed it, by 0.03, where the readings are known to 4 or 5% each. That "it agreed at −4.46" is the lowest ratio of the whole overlap, and no place where agreement began. And Benecke et al. stand among the works "reproduced". | As said. |
| 36 | 1811 to 1812 | "The density at \|η\| ≈ 1.8 … at η = 0" is a mean over 1.6 to 2.0 against a mean up to 0.4; "a log residual" is a root mean square. | As said. |
| 37 | 1814 to 1816 | σ = 208/82 wants "at energies far over the masses", and no proton–lead reading was opened. | As said; "no data read". |
| 38 | 1822 | "The weight has no total, so no π." It has no total; but the sphere's law, flat in h, has one, 1, and no π either. | "The weight has no total, and nothing here asks for one." |
| 39 | 1808 | "The read's address chart for ratios" is used nowhere else. pp and Pb–Pb are not said. | "The logarithm of a slope, on which ratios are laid evenly"; two clauses. |
| 40 | 3361 | §13.2's row gives η = −ln t to the read and "the rapidity, a logarithm" to the dual vantage as its cost. For a particle with no mass they are one logarithm. | Give both the logarithm; what the read has without it is σ. |

## Repairs: told twice, and where it is from (5)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 41 | 1940 to 1946 | §7.2 tells the first paragraph of §6.5 over again, next to a line that points to it, with rows 7, 9 and 13 again. | Cut to the pointer. |
| 42 | 1714 to 1750 | No source for any classical piece, nor for the wafer. The plans name Newton, Brewster, Fresnel, Smith; for an absorbing surface Humphreys-Owen 1961 and Azzam and Bashara; the wafer is from Solcore's example files, and the tables are Nunley et al. 2016, Aspnes and Studna 1983 and Jellison 1992. | Add them to the text and the list, each looked up. |
| 43 | 1741 to 1744 | The two forms (n² + 1)/n² and (n² − 2)/(2n) were seen after the run, and not found in print in one shallow search. | Say so. |
| 44 | 1809 to 1812, 1821 to 1822 | How the three laws came out is told twice in one section. | Once. |
| 45 | 3949 | "One share elsewhere" has five plans and no folders of runs. | Add them. |

## Three passages as they would stand

Rows 7 to 14 made, in place of lines 1716 to 1739:

> **The same share elsewhere: a crossover and a best point.** Set two amounts of a kind as parts of one whole,
> h + v = 1, with k = v/h. Two things can be kept of such a pair. One is a part, h = 1/(1 + k). The exchange k ↔ 1/k turns it into
> the other part, and the corner, h = v, is a *crossover*, half each. An RC divider's low-pass and high-pass shares of
> the squared voltage are 1/(1 + s²) and s²/(1 + s²), s = ωRC, k = s². The other is the product, 4hv = 4k/(1 + k)² =
> sech²(½ ln k). The exchange leaves it as it was, and the corner is a *best point*. Three cases give it, each worked
> from its own physics: the energy one ball passes to another at rest, head on, k the ratio of the masses; the power a
> load draws, of the most its source can give, k the ratio of the resistances (at the match half of all that is given
> is still lost in the source); and the light that goes straight in between two clear glasses, k the ratio of the
> indices. A driven series circuit has a best point too, with a width of its own: P/P_max = 1/(1 + s²),
> s = Q(ω/ω₀ − ω₀/ω), unchanged by ω ↔ ω₀²/ω. That 4hv can be written as 1/(1 + s²), by s = sinh(½ ln k), shows
> nothing, since anything between 0 and 1 can be. It is a likeness of form only: two masses, or a load and its source,
> are two buckets, not a relation space (R1692).
>
> In three more cases two quantities multiply to 1 (BLS). *A thin lens*, object and image counted from its focal points
> in focal lengths, has them at s and 1/s (Newton's x·x′ = f²). It shows both kinds: the image's size against the
> object's crosses 1 at s = 1, where each is two focal lengths from the lens, and the distance between them, for a true
> image, is least there. Counted from the lens it is a sum, f/u + f/v = 1, the pool table's contact (§10). *Brewster's
> angle*: the reflection of light swinging in the plane of the rays vanishes, between two unlike clear glasses, just
> where the slopes of the ray in and the ray on, from the upright, multiply to 1. That is at the slope n, the ratio of
> the indices, where the other slope is 1/n; in general it needs a root. The light swinging across the plane is then
> reflected with the amplitude (1 − n²)/(1 + n²). *The Smith chart* of a line without loss draws a load z, told against
> the line's own Z₀, at Γ = (z − 1)/(z + 1). A quarter wave of line takes z to 1/z and Γ to −Γ, and leaves the matched
> load alone. For a load that only stores, z = ix, any length of line is tangent addition on x, and the quarter wave is
> x ↦ −1/x. Light meeting a glass straight on is the load 1/n: it is sent back with the amplitude (1 − n)/(1 + n),
> crossing nought at n = 1 where the power sent back is least. Z₀ is the unit carried in.
>
> A pendulum and a small body's orbit are a third kind, the bounce's move (§4.1). T·√(g/ℓ) hangs on the amplitude alone,
> and T·√(GM/a³) = 2π. So a counted period gives the length, or the orbit's axis, once g or GM and the length of a tick
> are carried in. **Checked** (RWX, `plans/rwx-plan.md`, nothing killed; BLS, `plans/bls-plan.md`, in fractions, with
> three checks killed at first by the script's own miscount and run again). Every formula is classical. The sorting into
> three kinds is a reading, and not blind: a case someone else chose could need a fourth.

Rows 1 to 6, 13 and 43 made, in place of lines 1741 to 1750:

> **On a surface that absorbs the exchange breaks** (ABR, `plans/abr-plan.md`, R1490, R1501, R1502). With an index
> n(1 + iκ) the refracted slope is a complex number and no direction, and t₁t₂ = 1 cannot be met. To leading order in κ
> the product misses 1 by (n² + 1)/n²·κ. The reflection no longer vanishes: its floor is that miss squared, times a
> quarter of the lossless R_s there, ((n² − 1)/(2n²))²κ² in all. The angle of the floor moves only at second order, by
> (n² − 2)/(2n)·κ² in the slope. The floor's form is within 5% up to κ = 0.1 and fails at a metal's losses. The first
> and the last of these forms were seen after the run, and not found in print in one shallow search. [exact, to leading
> order]
>
> On a measured germanium wafer (ellipsometry at 75°, 77° and 79°, from Solcore's example files) the dip was foretold
> from bulk tables made by others (Nunley et al. 2016). Its *place*, taken where the phase between the two reflections
> crosses 90°, falls within 0.19° of the bare surface's at 160 wavelengths from 665 to 1530 nm. That tests n; what κ
> does to it, 0.06° at most, is too little to be seen. Its *floor*, the least of |r_p/r_s|, was foretold to be the bare
> surface's within 30%, and to give κ. Both were killed at every wavelength: it stands at 2.4 to 5.0 times the bare one
> (1.9 to 3.2 with both put through the same three angles). A film was then foretold to be the cause, one thickness for
> all. Of index 1.60, put in, and fitted to the floors one wavelength at a time, it comes out 4.2 to 4.7 nm at all 152,
> a native oxide's thickness, and 4.56 nm at all of them meets the floors within 30%. The film's part and the loss's
> add outright in the amplitude, and the film's is the larger. So the floor tells the loss only once the film is known.
> The film moves the place as well, by a quarter of a degree at most, and is most of what the bare surface misses. As
> with a curve over buried mass (§6.4.4, R1920), what lies near moves both, here the one far less than the other. κ and
> d/λ are both ratios, unmoved by scaling. [data: ABR; `runs/physics-cold/eighth-ge.py`]

Rows 21 to 27 made, in place of lines 1794 to 1801:

> *Gimbal lock* (DRN run 2). Three Euler angles fail where the pitch is 90°, and the frame they are told in says where
> that is. With the frame turned by ±60°, five of the flights passed within 1° of it by their ground truth, the nearest
> at 89.92°. The Euler angles, integrated by RK4 at sixteen calls a step, lost two to six orders of their accuracy on
> those, and at worst were off by 2.5 × 10⁻⁵ rad where they had been off by 1.5 × 10⁻¹⁰. The largest error of all,
> 2.7 × 10⁻⁵, came on a flight whose ground truth came no nearer than 85.7°: the path integrated is the gyro's, which
> drifts from it by up to ten degrees, so which flights came nearest is not well told. None failed at 500 readings a
> second. Two predictions were killed: errors over 10⁻³ rad, and six near flights. A turn held whole and carried on by
> the next turn has no such place, and its result is the same whatever the frame, by construction. That holds of the
> exponential as much as of the Cayley step, so it is no gain of the rational chart; what that gains is the calls. The
> MRPs do have a place where they fail, a full turn from their frame, and the switch at the half turn keeps them from
> it. There the exchange does its work: 88 switches in run 1, and no jump. [data: `runs/drn/gimbal.txt`,
> `runs/drn/drn.txt`]

A wording for the ruling of row 3, Tom's to approve or change, refining R1502:

> On an absorbing surface what lies on it moves the dip's place as well as its floor. The place is nearly the index's
> alone, and tells nothing of so small a loss. The floor holds the loss and the film together, added outright in the
> amplitude, and names neither until the other is known. Never say that the place reads the loss, that the film leaves
> it unmoved, or that the two add in quadrature.

What it keeps of R1502 is that κ and d/λ are both ratios, and that the floor holds more than the loss. What it takes
back is "the place depends on n and κ alone". It is R1920 over again, in optics.

## Seen on the way, outside these lines

- `plans/abr-plan.md`: "in quadrature" twice (205, 230); κ "from 0.013 to 0.13", which is 0.011 to 0.103 at the scored
  wavelengths [Ge]; and my own note of 27 December, that "a feature's where reads one thing" holds of this dip, which it
  does not. A dated note. R1501 has the first range too.
- `plans/rwx-plan.md`: R4 foretold the driven circuit's share unmoved under scaling, and the script never tried it. It
  holds by the formula. A dated note.
- `plans/drn-plan.md`: 9,648 for 8,798, and "up to five orders". A dated note.
- `plans/rap-plan.md`: the turn's weight for each unit of h is 1/√(hv), not half that. A dated note.
- *Reads and Writes* §13 (5376) has gold's "0.90 to 1.29"; it goes with row 19, with a change note.
- Galileo's row: the law wants 47.73° where Turyshev and Toth have 47.46°. The other reader and I both recall 47.7° in
  Anderson et al.'s own table, and neither could open it. One other copy found (an encyclopedia's) has 47.46° too. If
  the original has 47.7° the kill is a copying slip. It is behind a login, so it would be a line in `plans/to-do.md`.

## Set aside

- The reader would have two indices sorted as a bucket and the light's two amplitudes as h and v. It is so by
  `plans/relation-spaces.md`, but the passage needs only that the likeness is of form.
- That the sketch is long beside what it replaces. The first passage is about as long as it was; the second is twice as
  long, by two killed predictions and what the film does.

## Read and found to stand

Worked again: the divider, the collision, the load, the light and the driven circuit; the lens, Brewster's slope and the
chart's two moves; all three forms in κ; the hodograph, both chords, s·b = d/2 and the corner at b = d/2; the counts
past s as 1/s²; silver's kill; the five flybys' rows and which side of the corner each is on; (I − A)⁻¹(I + A); no call
a step against four, and sixteen; 88 switches; the four killed drone predictions, all told; η = ½ ln(v/h) = −ln t and
its weight; the three laws' columns; every residual; 0.59 and 0.84; 104/41 and 0.4654.

Not checked: the drone flights and the collider tables against their sources (the runs' outputs were read); Anderson et
al. 2008 and Geiger and Marsden 1913 in the original; the books the paper cites for the MRPs.

## What was done

27 December 2026 (Tom, asked whether to make the 45 repairs and record the wording: "yes, make the 45 repairs and record
the ruling"). All 45 are made, and the wording is R1923. §6.6 and §6.8 are written through again besides the drafted
passages, with nothing of theirs left out that the table does not name. Otherwise than listed or drafted:

- Row 42: Newton's lens and Fresnel's and Smith's pieces are not in the list. No record of Smith's article was found to
  check it by, and the other two are textbook matter. Brewster, Humphreys-Owen, Nunley et al., Aspnes and Studna,
  Jellison and Solcore's own paper are, each looked up. Azzam and Bashara's book was not found but in a review, and is
  left out.
- The places by the two older tables, 0.24° and 0.20°, are in a bracket.
- What lies outside the lines is done: the dated notes in the plans of ABR, RWX, DRN and RAP, *Reads and Writes* §13
  with essay 40's same figure, and a line for Anderson et al. in `plans/to-do.md`.
