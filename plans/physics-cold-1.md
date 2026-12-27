# *Reads and Writes in Physics*, read cold: its opening and sections 1 to 3

27 December 2026 (Tom: "yes, read the physics paper cold"). `papers/reads-and-writes-physics.md` as it stood at
38c43d05, lines 1 to 590: the front matter, the abstract, §1, §2 and the dictionary of §3. The rest is to be read a
part at a time. A Claude that had not seen the work read the first 335 lines of *Reads and Writes* and then these
straight through. I read them too, and neither saw the other's list first. Each point below was then checked in the
paper, in the rulings, or by calculation (`runs/physics-cold/first.py`, its parts named in brackets). The check of 22
December (`plans/physics-paper-check.md`, 77 items, all put right) is not gone over again. Line numbers are the
paper's as it stood. Two points are for Tom to settle, each with a wording drafted. The other 47 are repairs. Nothing
in the paper was changed by the reading.

**In short.** The mathematics these pages use is right almost everywhere, and so are the physics' figures. What is
wrong is mostly a condition that a sentence has lost, and one of these is in the abstract: a mass that is speeding up
does not pull "seven times as far along its acceleration as the look points", since the look then falls behind it and
not ahead. The paper's first test, "scale the world", is not the test it names, and it lets a mass or a lifetime
through as if it were no amount. And a reader meets 107 lines of the paper's own history before the abstract, part of
it since ruled otherwise.

## What was done

27 December 2026 (Tom, asked whether to make the 47 repairs and record both wordings: "yes, make the repairs and
record both wordings"). T1 is ruled as R1901 and T2 as R1902. The 47 repairs are made as listed below, with these
differences.

- T1: "How it is kept" and the rest stand as drafted. The history, 105 lines, is the last part of
  `papers/reads-and-writes-changes.md`, word for word, and that file's opening says which part a new note goes in.
- T2: §1.2 has the draft, with the two sentences on Buckingham's groups (row 23) set inside it. §1.1 says that
  *scaling* in its table is a change of the units.
- Row 12: "hardly", with the ripple's size at one spacing and at two, since a ripple under half a percent is still
  something.
- Row 23, the rest frequency: §1.3 now says that two bridges give no amount by themselves, a rest frequency, which gives
  a share of light's speed, and a baseline left in its own length, which gives an extent.
- Row 26: said in full in §1.3, and in §2, §13.2 and §13.4 as "the 1 declared a length (V = H)". The two lines of
  §13.1 that say "declares them equal" wait for that part's reading, with the rest that is listed as seen on the way.
- Row 42: the sentence was made to be followed, and points to §2 and §6.4.1.
- Row 47: the abstract keeps a short form of each, and §1.3 or §2 has the full one.

Checked: every repair was found at its one place in the text; nothing after §3 changed but the lines named in rows 26
and 40; the history moved is the same to the letter; `runs/physics-cold/first.py`, whose figures the repairs use, was
not changed. Not checked: the cited papers were not opened again, and `npm test` was not run.

## For Tom to settle (2)

**T1. The front matter** (5 to 111). Before the abstract stand 107 lines, 1,905 words, longer than the abstract itself
(1,165). Nearly all of it is the paper's history, "Since R1612", "Since 10 November", which R1235 and R1489 keep out
of a paper's body, and which *Reads and Writes* moved to a file of its own on 22 December. Some of it says what is no
longer held: a read as the heat map (31; R1881), a facing as every way the vertical and the horizontal relate (97;
R1744), the read's thumb declared the median (109; R1885), the DHV as a blueprint (67; R1096). Lines 69 to 73 are
taken back by lines 88 to 90. What a reader needs is a few things, and one of them is missing: that the paper's one
prediction is past its own line on today's best data (§12.2) [10].

One paragraph of it was put there by a ruling, so it is yours to take out: "Start here (R1440): the dual hemispherical
vantage is the mean … the single hemispherical vantage is the median". R1605, five days later, says never to make that
split an axis of its own, and *Reads and Writes* no longer opens with it. What it says stands in §13, among the seams.
Drafted, in place of the whole, about 320 words:

> *What is new (R1530, R1612): nothing in physics. The paper takes known results and says of each which parts one
> standpoint can read and which need an amount carried in. What is ours is that sorting, and §13's account of where
> the two vantages part. One prediction is on record, Ω_m = 1/π (§12.2). Its derivation is not accepted, and today's
> best data put it 4.3 of their errors off, past the 3 at which it is given up.*
>
> *Letters and words. The geometry is* Reads and Writes*'s (`papers/reads-and-writes.md`), and where the two differ
> that paper stands. This one keeps the older letters and words (R1720, R1725, R1726). h and v are that paper's a and
> b, two relations with no length. H and V are the same two given lengths, and V\* is the true breadth, which no read
> holds. The* corner *is the nexus, where the two are equal; the* sweep *is the relation space; the* heat *is the
> density, the weight per unit. A* read *is one act of K places on that weight, taken from one standpoint. The* single
> *hemispherical vantage (SHV) is one read's: ratios, and no size. The* dual *one (DHV) holds the whole shape at once.
> It gives h and v sizes and declares that the 1 is a length, which is written V = H (R1766). So an angle, a
> trigonometric function or a carried mean here is the DHV speaking, and a read's own results are rational in the
> slope s = v/h.*
>
> *How it is kept. A tag such as R1530 is a ruling, given with Tom's words in `papers/serial-parallel-nowhere.md`
> (SPN). Three capital letters, such as FWD, name a run: its plan is `plans/fwd-plan.md` and its scripts and results
> are in `runs/fwd/`. The marks [exact], [data] and the rest are §1.4's. A new physics result goes into the working
> record, `papers/physics.md`, first. What has changed, dated and in order, is at the end of
> `papers/reads-and-writes-changes.md`.*

The history would be moved there word for word.

**T2. The first test is not the test it names** (125, 262 to 273; 198, 551 to 553). "Scale the world, every length
multiplied by one factor: a read or an extent is unchanged and a write moves (the test of dimensional analysis,
Bridgman's and Buckingham's)." Theirs is a change of the units, each base unit by a factor of its own: length, mass
and time. With lengths alone multiplied, a mass in kilograms, a lifetime in seconds and a rest frequency do not move
[13], and the paper calls all three amounts. The same two changes are run together over ticks. §1.1 and §2 say that a
count of ticks is unmoved by scaling, and §4.1 that a ball and its bounce made four times as large, under the same
pull, take twice as many. Both are right. A change of units moves no count, and a change of the world can. In
geometry, where only lengths are met, the two changes come to one, which is why *Reads and Writes* can say "scaling"
with no harm. Drafted, for §1.2, the abstract following it:

> **Change the units.** Give each base unit a factor of its own: the metre, the kilogram, the second. A quantity whose
> number moves is an amount, and somewhere an amount was carried in to give it its size, or it is itself a thing with
> a size, a write. A quantity that no such factor moves can be a read where it is continuous, a direction or a ratio,
> held by one standpoint or, as an extent, by two together. Where it is discrete it is a count, a description laid
> over things. This is dimensional analysis (Bridgman 1922; Buckingham 1914). Where only lengths are met, it is the
> same as making the whole world larger, the observer with it, and *Reads and Writes* says it so: scaling. Where a law
> has an amount in it the two part. Change the second and a bounce takes the same ticks. Make the ball and its height
> four times as large, under the same pull, and it takes twice as many (§4.1). The test is needed for a read and is
> not enough: π is moved by nothing, and it is no read.

It would refine R788 and R896 for physics, where "moved by scaling" would mean moved by a change of units.

## Repairs: said as so, and not so as it stands (23)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 139 to 140, the abstract | "A mass speeding up pulls toward a place seven times as far along its acceleration as the look points." That is so of a mass at rest now but accelerating, as §6.4.2 says. A mass that set out one light-time ago is seen ½aT² *behind* where it is, and pulls toward 7⁄2 aT² ahead [12]. | "a mass at rest for the moment, but accelerating, is looked at a little way along its acceleration, and pulls toward a place seven times as far". |
| 2 | 120, 197, 264, 549 | An extent is "a ratio of their slopes". It is had from the two slopes and is no function of their ratio: slopes 1 and 1 give half a baseline, 2 and 2 a whole one [14]. | "a number got from their two slopes". |
| 3 | 550 and 585 | 1/(d/B) = 1/s₁ + 1/s₂ holds of slopes taken off the baseline, and "the reciprocal of a sum of two reads" of slopes taken off the look square to it [6]. Neither says which. | Say "off the baseline" at 550, as §7.1 does, and "off the look" at 585. |
| 4 | 339 to 341 | "The gradient of the heat … per unit of ln s is zero at the corner." The heat's gradient by ln s is steepest there. What is zero there is the gradient of the density per unit of ln s, which is ½ sech(ln s) [15]. | "per unit of ln s the density is ½·sech(ln s), and its gradient is zero at the corner". |
| 5 | 150 to 152, the abstract | "An even spread of states falls on the first with real amplitudes and on the second with complex ones." It does with three outcomes and real amplitudes, and with two outcomes and complex ones, as §8.1 says. Two real ones fall on a line [9]. | Add "of three outcomes" and "of two". |
| 6 | 147, 530 | "A spread whose widths add as squares is the Gaussian." Any two independent spreads of finite variance add so [16]. | "a spread that keeps its shape while its widths add as squares". |
| 7 | 502 to 508, stacking | Three clauses "Then it is the Cauchy". A weight all at the foot meets them too, and they leave the width free, γ times the height for any γ [17]. That the weight has a finite total is used and not said. | "Let the weight have a finite total and not all lie at the foot"; "the Cauchy, its scale the height times a constant, which turning fixes at 1". |
| 8 | 391 to 396 | The line's law is given over one side of home (2/π) and the plane's over the whole plane (1/2π), in one paragraph, just after h and v are shares from 0 to 1. Over the part of the plane where both are positive the second comes to ¼ [18]. | "both signs counted". |
| 9 | 394 | "With a second thumb crossed with the first … the readings follow the two-dimensional Cauchy." Only if every direction in front counts alike. Two even turns, one after the other, put 0.41 within √3 of the look and not ½ [18]. | Add "every direction in front alike". |
| 10 | 400, 487 to 489 | "A turn … leaves the even turn's map unmoved." With both sides of home counted. The stretch from h to v that 391 speaks of is carried past the horizon [18]. | Add the words, as *Reads and Writes* §7 has them. |
| 11 | 397 | The heat is "a continuous weight over the directions, hottest along the look". Over the directions it is even. It is highest at home per unit of slope, at the corner per unit of ln s, and at the corner on the chord [2]. | "highest along the look per unit of slope". |
| 12 | 241 to 242 | "Past the corner a read cannot tell discrete writes from a continuum, the half-ripple about 2e^(−2πH)." H is in spacings of the writes, which is not said, and "cannot" needs a limit on what is told: the ripple is 0.0037 at one spacing and 7·10⁻⁶ at two [19]. | "With the thumb H spacings of the writes, all that tells them from a continuum is a ripple of about …, under half a percent at one". |
| 13 | 459, 466 to 469 | "A transcendental at every point only in the angle's chart", "the only one with a transcendental coordinate", "the DHV pays a transcendental at every point". The slope tan 1 has the angle 1, ln s is transcendental at every rational slope but 1, and §2 uses that chart twice [1]. | "of these four, the only one"; "at every rational slope but home", as *Reads and Writes* §2 says. |
| 14 | 159, 305, 461 | The total is "the one chart-free number". The weight of every stretch is the same in every chart, home to the corner's among them, and so is the median; 456 says as much. | "the same number in every chart". |
| 15 | 432 to 434 | "Of the kernels one meets in physics, only the Cauchy's response is a pure phasor", shown by five others that miss it. No list is needed: a law has one transform and a transform one law, so a law whose response is a pure fading phasor *is* the Cauchy. | Say that, and keep the five as examples [7]. |
| 16 | 436 to 438 | "So sums of reads and reciprocals of reads stay reads." What stays is the Cauchy family, and what is added is where two reads' picks land. A read is not one value on the map (408). | "Where two independent turns land, one taken from where the other landed, … stay in the Cauchy family". |
| 17 | 413 to 414 | A look points to where a moving mass was "and its pull to where it is", and late arrival is "why". It is why for the look only, and the pull is so for a mass moving evenly, in a weak field (§6.4.2). | "which is why a look points to where a moving mass was. (An evenly moving mass's pull points to where it is, §6.4.2.)" |
| 18 | 444 | "Fresnel's amplitudes" on h² + v² = 1. As they are usually written they are not: at glass, straight on, r² + t² = 0.68. Weighted by the flux it is 1 [20]. | "Fresnel's amplitudes, weighted by the flux". |
| 19 | 409 | hv = ½·sech(ln(v/h)) is so of the arc's h and v. On the chord, "the read's own frame", hv is smaller at every slope, 0.25 at the corner [22]. | "with the arc's h and v (below)", here and for h·v·v₂. |
| 20 | 574 | ωτ is "how close a thing will pass, as a share of its distance". The share is ωτ/√(1 + (ωτ)²), as §4.1 says: 0.707 where ωτ is 1 [4]. | Give §4.1's form in the row. |
| 21 | 577 | "A boost along the axis adds the rapidity" to the pseudorapidity. For a thing without mass. A proton at 0.5 GeV across the beam moves 1.25 for a boost of 1 [5]. | Add "for a massless particle", as §6.8 does. |
| 22 | 588 | "A vector's two components … a galaxy's ellipticity." An ellipticity is not a vector: turned a half turn it is itself again [21]. And "unmoved by averaging" is neither of the two tests. | "Two components of one thing, read at one instant"; sorted by the first test. |
| 23 | 222; 270; 293; 455; 527; 583 | Six small ones. "Angles fix a figure": a triangle, and not a rectangle. Buckingham's groups "are reads or extents": with one base unit, and a Reynolds number is neither. A rest frequency gives the speed as a share of light's, not a speed. A *density* in h and v goes by the chain rule, a value by substitution. "The width is the rate": the half-width, and the amplitude's rate. Watts a square metre need the source's height as well as its power. | The words named. |

## Repairs: one line against another (15)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 24 | 118 | A read is "taken from a standpoint, turning there". 378: it is one act with no duration, and nothing in it turns (R1637, R1643). | Drop "turning there". |
| 25 | 163 | "Writes measured directly bypass the read." 95 and §6.4.1: there is no write without a read (R1317). | "a thing's size, measured directly, is no read's"; the same at 3427, when §13 is read. |
| 26 | 157, 312 to 322, 451, 487 | The DHV "declares V equal to H". By R1766 what it declares is that the 1 is a length, and it never declares the two equal. Written V = H, the sign can stay. The same words are in §13.2 and §13.4. | Say it once in §1.3 in R1766's words, with V = H as its sign, and elsewhere "the 1 declared a length (V = H)". |
| 27 | 287; 306, 372, 387 | V is "a drawing … not its breadth; V\* is that breadth", and "V, the other party's breadth". And a, b and c are members, never parties (R1823). | V\* wherever the true breadth is meant; "the other member's". "Once a bridge makes V\* known". |
| 28 | 332 to 334 | "A bridge that sets V supplies the far end, and with it the normalization (the 2/π …)." At 312 it is the declaration that brings π, "not a measurement", and 392 uses 2/π with no bridge. | "The declaration supplies the 2/π, and a bridge the size". |
| 29 | 314 to 316 | "Its thumb is the stage's median." The thumb is a gap. Laid from home it ends at the corner, which is the stage's median (R1822, R1718). "One thumb halving every direction's heat in distance whatever H is": neither reader found a sense for it. | "That the thumb, laid from home, ends at the stage's median is a result of the exchange". Cut the rest. |
| 30 | 213, 215, 222 | "A read holds one facing"; "facings joined"; a polygon "unmoved by place, facing and size". A facing is a member as kept reads count it, and how many there are is not in a read (R1744, R1817). At 222 a turn is meant. | "a read holds one relation"; "members joined"; "place, turn and size". |
| 31 | 277 to 279 | "A dipole that keeps its direction and size whatever is counted belongs to the observer's motion." The one a motion gives does not keep its size: 5.3 to 6.6 β by the slice counted (§5.2) [23]. §5.2 divides the paint's part out first, and §12.1 says the test rightly. | §12.1's sentence: "The directions' part must be the same whatever is counted; where it is not, part of the effect belongs to what arrives". |
| 32 | 319 | "Only a completed shape held whole … declares nothing." *Reads and Writes* §6 has a second whole, one counted by a record (R1814). | Add it. |
| 33 | 165 to 167 | A cluster's distance "by the median with no declaration, where a per-star distance with a mean needs a declared prior". Two questions side by side. The standard route for a cluster, averaging the parallaxes, meets the median (§13.2). | Add "as the standard average does". |
| 34 | 14, 167 to 169 | "Never a different number for the same question." By §13.1 a difference in number is first taken as a difference in question, so this could hardly have come out otherwise. | "The paper sorts the seams so (§13.1): where two numbers differ, it says which question each answers, and it has met no case where that could not be done". |
| 35 | 536 | "Each run one that could have failed", of five. §12.3: one of the five, GRH, tests a formula both routes share. What could have failed is the data against it, and not the two routes' agreement. | "each run one that the data could have failed (§12.3)". |
| 36 | 135, 581 | A line's width and its decay time are "one quantity read two ways". §4.3: "Neither is read from a standpoint". | "one quantity had two ways". |
| 37 | 354; 349 | Wander's world "is not used here", and §4.1 cites `sky-city.html` inside an [exact] section. And [exact] is "arithmetic checked to its last digit", beside marks such as "[exact, to 10⁻³¹]". | "are not used as evidence"; "exact arithmetic, or arithmetic carried far past the figure given". |
| 38 | 383, 401 to 405 | The thumb is "the read's one 1", its unit (R1757), and the sweep "the read's" unit too. "No part of it is a sweep" is so of the open one; the stretch between two picked points is a second kind (R1670). | "whole" for the sweep, "unit" for the thumb; add the second kind in a line. |

## Repairs: cannot be followed as they stand (6)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 39 | 21 on | V = H at 21, [h : v] at 119, 2hv and the corner at 137, the sweep at 79, the heat at 56, "SHV" at 160, each before it is said what it is. | T1's second paragraph. In the abstract, "h and v, the two shares of a direction". |
| 40 | throughout | 183 tags of 128 rulings, and three-letter codes, with no word on what they are. "Code and data" has no line for eleven of the runs these pages cite: CDW, CHN, CRC, FRM, FWD, GRH, HYP, RLL, RUT, RWC and VGT. | T1's third paragraph, and the lines. |
| 41 | 247 | "This paper takes the line at its word." No line has been quoted. | "If physics is written, as the abstract says, two questions follow." |
| 42 | 235 to 237 | The cycle "collapses to one read on the stage (the relay's heights add) and does not close in the play (RWC's precession, the step squared each round)". It cannot be read without §6.4.1. | "(§6.4.1)", and leave it there. |
| 43 | 445, 452, 587 | "RUT's supplement", "the sum share's weight", "the sum cut": none is said here or pointed to. | A few words each, or cut. |
| 44 | 343, 540; 563 to 588 | Two tunnels' depths, one "within one error" and one pair 16% high and 21% low, are different sites, and the second does not say so; "§6" is §6.4.4. In the dictionary "none" stands under "sorted by" in four rows and is explained for the other column. | "at Březno"; the pointer; say what "none" means there. |

## Repairs: history, and told more than once (3)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 45 | 266 to 268 | "Until 10 November this paper … called every joining a write; R788 keeps …": history in the body (R1235). | "A count kept is not a write; the things it is kept in are." |
| 46 | 7, 175, 250 | "'No new physics' is not repeated in the body", and it is, twice. | Keep it at the front and at 175. |
| 47 | the abstract, §1.3, §2 | Told three to six times: the pivot, the picked point and the thumb (118, 284, 303, 381); the total a completion named π/2 (159, 305, 328, 391, 461); V = H as a drawing (157, 286, 312, 451); the weight a premise no data settle (148, 186, 510); boosts and detectors not relation spaces (374, 475, 567); what an extent is (119, 187, 264, 549); what stands for where a thing is (317, 388). | One full telling each, in §1.3 or §2, and a pointer from the rest. |

## Seen on the way, outside these lines

- 2911 and 3241 say that one read leaves one bit "whatever K". It is log₂ K of them (R1821). For the reading of §13.
- V = H is in fourteen more lines from §4 on. Where one says "declared equal", it goes as its part is read.
- *Reads and Writes* §2, "The total is a completion", calls the total "the one number that does not depend on the
  chart". Row 14's repair would do there too: "one number, whatever the chart".

## Set aside

- I had asked whether a galaxy's two ellipticities are a relation space at all, since the dictionary's rows are said
  to share a form only (567). They are among the ones identified (`plans/relation-spaces.md`), so the row stays, with
  row 22's repair.

## Read and found to stand

Worked again by the reader or by me: the density, its median and quartiles, and the chord's, 1/√2 and 1 − 1/√2; the
weight in all four charts; the total by Euler's split, sixteen digits at twenty-four terms of each, and Machin's
28561; hv = ½ sech(ln s) and h·v·v₂ highest on the diagonal; the pole, the phasor and the steps of the stacking proof;
i left where it is by every turn, and 1 + i sent to −1 + 2i; the boost's weight in its three charts, ½ ⊕ ½ = 4/5 and 3
· 3 = 9; the rest mass as a geometric mean; x/ẋ = d/u; the gradient's 1/√3; the 2n − 4 fractions; the ripple's
2e^(−2πH); a sheet's pull; the quasars' 62 to 70% and "nearly three times"; 2β with no cut; the cos³ law; the Bloch
point's height and foot; Březno's +16% and −21%, and the other tunnel within one error; p = 0.13 for the five
lifetimes. Every pointer to a section lands on its passage but the one in row 44.

## Not checked

What kind of bias Smith and Eichhorn mean by the transformation bias, which 255 gives to a distance "with no mean": a
thing with no mean has none in the usual sense. The papers cited were not opened again. `npm test` was not run, since
no page is touched.
