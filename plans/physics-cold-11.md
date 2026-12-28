# *Reads and Writes in Physics*, read cold: section 9

28 December 2026 (Tom, asked whether to read it next: "yes"). `papers/reads-and-writes-physics.md` as it stood at
d558773a, lines 2354 to 2623: LIGO, the tide and the pole, the buckets, galaxies and radio sources, the bursts' sky,
Gaia's, and the reads in slots and in a loop. What stands before it was read already (`plans/physics-cold-1.md` to
`plans/physics-cold-10.md`), and §10 on is to follow. Two Claudes that had not seen the work read these lines too, one
to 2425 and one from there. The first one's report was in before I had a list of my own, so for that half mine is a
check of theirs and not a third reading. Each point was then looked up in the paper and in the runs' own plans, or
worked again (`runs/physics-cold/eleventh.py`, its parts named in brackets). Line numbers are the paper's as it stood.
There are 45 repairs. None of them moves a ruling, so no wording is offered for one. Nothing in the paper was changed by
the reading. The repairs were made the same day, below.

**In short.** The measured figures are nearly all as the runs have them. Four statements are wrong in themselves: that
two independent channels of equal spread are enough for the turn's numbers, where they have to be normal (row 1); that
Boole's map keeps ds/s² (row 31); that every Gaussian prime has a slope other than 0 and ±1 (row 34); and a count of
slopes off by 2,000 (row 29). Three conclusions go past their runs: what a Cauchy shows of its cause (row 14), what a
split of totals carries (row 17), and that a gear's overshoot is its cap's (row 40). In the tide's test the quartiles
could hardly have failed, since the narrow band alone puts them there (row 7). And the section is short of its kills:
LIGO's five, two of KDT's three, SMN's two, and one or more each of BIT, CBU, ISO, BXP and BTL's runs 1, 3 and 5 are not
told, or not told as kills.

## Repairs to 2356 to 2424: two detectors, the tide, the buckets (15)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 2376 to 2378 | "Two independent centred channels of equal spread make a pair even over the facings." Only if each is normal. Two flat channels give quartiles 0.500 and 2.006, two Laplace ones 0.333 and 3.0 [1], and K1 over M2 at 2413 is the paper's own case against it. 2422 says it right: "two centred normals". | As drafted. |
| 2 | 2356 to 2372 | The LIGO passage tells no kill. Run 1 lost four predictions (G1, G3, G6 and G7) and run 2 one (G9). "Through the whitened band" and "each channel drawn at its own spread" are what was put right after them: undrawn, the median of \|L1/H1\| was 0.9315. Run 3 planned three segments, and one had no data. | Tell them, and say which figures are run 3's. |
| 3 | 2358 to 2361 | ν = 15.9, the million in log-likelihood and the transient are of one detector, H1, on run 1's segment. The passage gives them of "each", beside figures from two other segments. | Name the segment and the detector. |
| 4 | 2370 to 2372 | "A disturbance shared at one instant would have broken this; none did." The test sees only what the two share all along: a lasting correlation of 1% moves the distance by 0.003, one of 0.2% by 0.0006 [2]. A brief one it cannot see, and a wave comes to the two sites up to 10 ms apart. | "A part shared throughout, of about a hundredth or more, would have broken this". |
| 5 | 2368 | "A sampling scale of 0.00094" is 1.36/√N for independent samples [2], which whitened strain in a band is not quite. | Say what it is. |
| 6 | 2378 to 2380 | SMN is said to be told "below and in §12". It is told in neither, only named. Its first run lost two predictions of four, and one station of six failed in its second. ISO's first sample failed its premise; the case is KiDS's. | A sentence on SMN with its kills and its plan; "KiDS" for ISO. |
| 7 | 2382 to 2402 | The tide's test is told as if every figure could have failed. White noise kept in the same narrow band gives quartiles −0.999, 0 and 0.9995 and 1,175 to 1,182 crossings [3]: the band alone puts them there. The kurtosis could fail (noise comes no nearer than −1.18 to the tides' −1.49), and so, for the most part, could the distance (noise is at or under 0.0015 in under one year of a hundred). | As drafted. |
| 8 | 2389 to 2390 | The first quartiles run from −1.0028 (Los Angeles) to −0.9972, not from −0.9997. Charleston's is −1.0017. | "−1.0028 to −0.9972". |
| 9 | 2399 to 2400 | "Run 1 … was killed only by a crossing count." That is the tide's part. All three parts were killed: the caesium ratio's slope came out −0.301 a year against −0.313, its start 0.82 against at least 0.85, and one GPS residual 3.52 mm against 3.10. Run 2 left both out, as they are not relation spaces (R1692). | Tell the three. |
| 10 | 2396 to 2399 | 9,496 days are 21.9 turns of the pole. The "about 20" is after a year is cut from each end [4]. The 41 crossings lie at the band's very end. "A circle to about 1.4%" rests on the two r.m.s. alone. | Say all three. |
| 11 | 2383 to 2384 | "Keeping η² + (η′/ω)²" holds for a steady line at ω. Over a year with noise in the band it is nearly kept. | Add it. |
| 12 | 2415 to 2418 | a and b are the two tides' heights, amounts with metres, in a paper where a and b are elsewhere the relations. The bands for B2 are left out: ±0.05 to ±0.07 on the middle and the width, 0.03 on the distance. Misses of 0.001 to 0.007 can be weighed only against them. | A₁ and A₂; give the bands; say A is Boston. |
| 13 | 2423 to 2424 | "z named a year ahead in B2." z came from 2024 and was tried on 2023, so a year behind. "Nothing fitted in B1": the ratio's median is divided out, which the plan counts as one free number. | "From another year"; "nothing but the median". |
| 14 | 2419 to 2421 | "The law follows what turns what, not the instrument count." LIGO, two lines on, has the turn's numbers with nothing turning one into the other. One phase driving both gives a Cauchy; a Cauchy does not show that one does. | As drafted. |
| 15 | 2391 to 2404 | That these are reproductions, and no evidence for the stage, is said at 2400, 2403, 2422 and 2424. | Once, at the end of each passage. |

## Repairs to 2426 to 2623: which weight, measured pairs, slots and loops (30)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 16 | 2427 to 2441 | Which weight a "direction" carries is asked of L1/H1. The same section says that this is a ratio of two buckets, and §13's table has "not a direction". | "The ratio of two channels" throughout. |
| 17 | 2431 to 2436 | "A split of two totals [carries] the sum share's." It does because each total is of two squares of normals. With four squares a side the quartiles are 0.484 and 2.064, with eight 0.610 and 1.640 [11]. So "the weight follows what is read" is too much, and "on one instrument" it is two. | As drafted. |
| 18 | 2431 | H₁, H₂, L₁ and L₂ are samples one after another. They read as the detectors H1 and L1. | H(2k) and H(2k + 1). |
| 19 | 2446 to 2449 | "The mark of an instrumental elongation" is a reading made afterwards, told as found. "The next place to ask" is answered in the next sentence. | "Read afterwards as"; cut the second. |
| 20 | 2452 to 2456 | That the direction "carries the turn's weight" is told as what was found. Once the doubled angle is even, the slope is a Cauchy, whatever the sizes; PQU's own plan says "follow exactly". What the data add is that the angle is even, and that the shuffle leaves the law. | As drafted. |
| 21 | 2459 to 2462 | The four other patches' shuffle is 4.0 to 5.4% off; 5.8% is G9's. "Again under the bound" means that the prediction on e₁ was killed on all four. | Say both. |
| 22 | 2464 to 2467 | Of the 1,032,689 radio sources 918,984, 89%, have a polarization under three of their errors [14]. So most of these angles are largely noise, and so may be their evenness. | Give the split and say it. |
| 23 | 2470 to 2476 | The lean is "toward the feeds' axes … the instrument's leakage". That was a reading made afterwards, and the last sentence has it as fact. Among the strong sources the pattern comes back every 45° and not at the axes alone. Whether that survey's feeds have such axes was not checked. | "Read afterwards as leakage, not shown". |
| 24 | 2472 to 2474 | The rounding is given for the means that shrink. The medians' shrinking, killed too, came out at 6.47 on the whole sample, under the 6.86 to 11.23 that rounding gives, and stands unexplained. | Add it. |
| 25 | 2484 to 2487 | The geometric model "undershoots the measured curve slightly". It had been predicted to overshoot, at 1.28 to 1.45, and was killed (KBXM). A χ² of 0.71 on 7 degrees is closer than chance gives about 998 times in 1,000, which the plan notes and does not explain. | Say both. |
| 26 | 2495 to 2496 | "Any one focus departs by fifty times the sampling." That is the spread from focus to focus, 54 times an even sky's. A focus near 35° of latitude hardly departs, as the same paragraph says. | "From focus to focus the spread is". |
| 27 | 2491 to 2492 | The plan was for stars to magnitude 9, 177,426 of them. A slip of rounding read 168,766, to 8.95. The paper gives the second as if planned. | Say so. |
| 28 | 2505 to 2514 | BIT's own kill, by KiDS's 553 ties, is not told here. The next paragraph has it as CBU's. | Tell it here. |
| 29 | 2521 | "2,680,429 slopes" are 2,678,429: 2,080,768 and 597,661 [13]. | Put right. |
| 30 | 2522 to 2526 | CBU's other kills are left out: nine tenths wrong were predicted at 55 bits and a quarter was found, printed here with no mention; k = 2 was to settle no later than k = 5; and in run 3 the arctangent reader failed earlier than its band, and by a wider gap. | Tell them in a sentence. |
| 31 | 2530 to 2532 | "At k = 1, Boole's own x − 1/x, the measure ds/s² is infinite." Boole's map keeps dx. The one that keeps ds/s² is s/(1 − s²), which is Boole's with x = −1/s [12]. The "0.46 to 0.50" are the ratio of two scales, n = 50 to n = 10, against 0.447, and read as if they were the power. | As drafted. |
| 32 | 2526 to 2528 | "The odd degree-2 rational maps … are ks/(1 − s²)", each keeping one Cauchy "and no other". The other family, (s − 1/s)/k, is left out, k has to be over 1, and "no other" was checked among Cauchys centred at home. | Add the three. |
| 33 | 2532 to 2539 | The doubling is said to have one law "over all densities", and three lines on to keep "many laws". The many have no density. That all the moments vanish also needs a density's to fall to nothing. | Say both. |
| 34 | 2540 to 2542 | "A Gaussian prime's slope b/a is rational and neither 0 nor ±1." That of 1 + i is 1, and those of 3 and 7 are 0. | "A Gaussian prime over an odd prime 4k + 1". |
| 35 | 2554 to 2556 | Tangent sums fall to the Cauchy "as \|c₁\|ⁿ (c₁ = E[w²])". That is of sums wrapped at the horizon, one past it going on from home, which the run did and the text does not say. A plain sum of positive slopes goes by E[w], which is much slower: 0.74 against 0.21 a term for one made-up spread [10]. | Say that the sums are wrapped. |
| 36 | 2565 to 2567 | "37 bits right in every one … 49 in the median" are counted two ways. The 49th is the first wrong, so 48. | "48". |
| 37 | 2579 to 2582 | Of BTL's first run only "the recovery times were killed". So were the sign rule on KiDS, the rational score's response on both, and the count's range. "At every jump size" the bit costs slew; on LIGO at one decade the two tied. | Tell them; "past one decade". |
| 38 | 2595 to 2598 | Of 0.38 and 0.62 only the first is outside the band, 0.5 to 1.3. The count of calls was also killed, as scripted, where the text says "no transcendental call". | Say both. |
| 39 | 2604 to 2606 | "Was the one cell slower." The geared filter was slower in others, 34.5 against 25.5 on LIGO at m = 3. That cell is the one outside its band. | "The one cell outside its band". |
| 40 | 2611 to 2618, 3767 | "Most of run 3's overshoot was its step cap, not its one bit." On LIGO the capped one-bit reader overshot 1.29 against the gearshift's 1.21. The fall is KiDS's alone, 0.88 against 2.97, and run 3's largest, at m = 3, were not run again. On KiDS 128 slots overshot more than one bit, which was killed and is not told. | As drafted, and §13's line with it. |
| 41 | 2443 to 2623 | The section tells kills by their codes: G0, G1, G4, G5, KCC, KC2A, KC3A, KC5I, F3, KCNA. None is explained, and "4B", T(δ), "the flashlight", "gear" and "score" are used before they are said, or never. | The words for the codes; a clause for each term. |
| 42 | 2426 to 2570 | P is a ratio of totals and then a polarized flux; Q is Stokes's and then a share of sky; m is a depth in bits, a moment's number and a count of like bits. "The same two data sets" at 2505 follows three others. | A letter each; "LIGO and KiDS". |
| 43 | 2505 to 2623 | BIT, CBU and BTL are told at length here and again in §13.3, with the same figures. | The figures here; §13.3 to point back when it is read. |
| 44 | 2354 to 2623, 4135 | "Code and data" does not list ISO, PQU, EXP, BXP, GSC or SMN. About a dozen works cited here are not in the references (Bahcall and Soneira, Briggs et al., Dixon and Mood, Kesten, Jayant, Kassam, Boole, Rényi, Kawada and Itô among them), nor are the sources of the data: NOAA, IERS, KiDS-450, SDSS, NVSS, the burst catalogues. | List them, each looked up first. |
| 45 | 2356 to 2623 | Sixteen passages follow one another with no headings, and many end in the same two sentences. Some lines are broken or unwrapped (2364, 2411, 2456, 2523). | Four headings: two channels; pairs that turn; a read in slots; the cycle in a loop. Rewrap. |

## The passages, as they would stand

**Row 1.**

> Their ratio has the turn's numbers because each channel, whitened, is close to normal: two independent centred normals
> of equal spread are a pair even over all directions, and the ratio of such a pair is a Cauchy (classical). Equal
> spread alone would not do it. Two flat channels would give quartiles 0.50 and 2.00 in place of 0.41 and 2.41.

**Row 7.**

> Not all of these could have failed. Keep any noise in so narrow a band and its height and rate go round at nearly one
> pace, so the quartiles fall near −1, 0 and +1 and the crossings near two a period whatever was there. What tells the
> tide from noise is that its size holds: the kurtosis is a sine's, −1.49, where noise in the same band comes no nearer
> than about −1.2, and the count is more even than noise leaves it in all but about one year of a hundred.

**Row 14.**

> So two instruments, each had alone, carry the turn where one phase drives both, and two oscillations at one instrument
> do not. It does not go the other way: a Cauchy in a ratio does not show that one thing turns the two. LIGO's ratio has
> the same numbers with nothing turning one channel into the other, because its two channels are centred normals of
> equal spread.

**Row 17.**

> From the same samples, a ratio of two totals of two squares each has the sum share's quartiles. Two is what does it:
> with four squares a side they would be 0.48 and 2.06, nearer 1 the more there are. So how a measured ratio falls goes
> by how it was put together, and it says nothing of the stage's weight (R1695).

**Row 20.**

> The doubled angle is even to 0.0031, so the premise holds, and with it the rest follows: a pair whose angle is even
> has a Cauchy for its slope, whatever its sizes (Arnold and Brockett 1992). The quartiles, 0.4167 and 2.4218, say no
> more than that. What the run adds is the shuffle. With the same values in each part and the two made independent, the
> quartiles leave the turn's by 4.6% and 5.8%, so here it is the evenness that carries the law and not each part's own
> shape.

**Row 31.**

> At k = 1 there is no such law. The map s/(1 − s²) keeps ds/s², whose total has no end, as Boole's x − 1/x keeps dx,
> the same map with x = −1/s. A spread started on it narrows toward home as n^(−1/2): from n = 10 to n = 50 its scale
> fell to 0.46 to 0.50 of what it was, where the rule gives 0.447, its shape a Cauchy's to 0.002.

**Row 40.**

> One bit with this capped gear overshot 1.29 on LIGO, against 1.21 for run 3's gear, and 0.88 on KiDS, against 2.97. So
> on KiDS the cap took most of the overshoot away and on LIGO none of it. Run 3's largest, at m = 3, were not run again.
> And 128 slots, which were to overshoot less than one bit, did so on LIGO and not on KiDS (1.27 against 0.88: killed).

## Seen on the way, outside these lines

- §13.3 has row 40's claim too, "most of it the gear's step cap" (3767); it should change with it.
- §13.3's paragraph on BIT says "a sweep leaves one bit" whatever K; one read of K slots leaves log₂ K (R1821). It is
  kept for the reading of §13, with the others of its kind.
- §13's table gives ISO's shuffle as 4.0 to 5.8%, which is right for five patches.

## Set aside

- That FWD's second start had no data and 1258000000 was chosen afterwards. The plan says so, and the paper names the
  two segments it used.
- That "each its own stage, its height and rate" is hard to follow at 2409. It is short, and right.
- That FWD's slope at the corner is "under 0.013" where the largest is 0.0134. The plan rounds it so.

## Read and found to stand

Worked again: the buckets' quartiles, 0.5905 and 1.6936 [5]; the chord's cost, 0.0310 bits [6]; π − 3 for Bayes and
Laplace's weight and 3 − π for the posit's [7]; 8/π² for the median and for the mean of ln s [8]; the plane's rings, and
1/3 and 1 − 1/√2 for the near square and disc [9]; the sum share's 1/3 and 3 [11]. Against the plans and outputs, by me
or by one of the two readers: LIGO's figures on both of run 3's segments; the tides' and the pole's apart from the rows
above; BKT's z, misses and distances; FWD's; ISO's on all five patches; PQU's, EXP's, GSC's, BIT's, CBU's, CNS's and
BTL's but for the rows above. That one fixed rational slope other than 0 and ±1 is enough to leave only the Cauchy
unchanged stands, on Niven and on Weyl.

Not checked: the papers cited, which were not opened for this reading; whether the survey behind PQU has feeds with
axes; what §9 says was searched for; and no run was run again.

## What was done

28 December 2026 (Tom, asked whether to make the 45 repairs: "yes, make the 45 repairs"). All 45, the section written
through again under four headings. Where the text went another way than the row, or further:

- Row 6: of ground motion the paper now gives both runs, the two predictions killed in the first, and the one station of
  six where the second's ratio was past its bound.
- Row 17: the heights are within 0.6% and 1.1% (0.24718 against ¼), where the text had 1.2%, and the slope at the corner
  is "about 0.013" of the height.
- Row 40: §13.3's line has the cap on KiDS mostly, and on LIGO not. Its other figures wait for the reading of §13, with
  row 43.
- Row 42: a ratio of totals is T, a depth in bits d, a tide's sizes A₁ and A₂. The letter m is left for the moments and
  for a count of like answers, which stand far apart and are each said.
- Row 44: the six runs and the sources of the data are listed, and 19 references are added. Each was looked up in a
  catalogue of publications; none was opened, and each says so. Lévy's volume, 67, and Boole's entry are as they were
  known or listed here already. Kronecker and Hecke are named without a reference.
- Outside the lines: *Reads and Writes* §12 had "one instrument" for the two detectors, and "a split of two totals"
  without the two squares; both are put right, with C12.2. The plan of BTL's third run has a dated note: 0.62 is inside
  its band.
