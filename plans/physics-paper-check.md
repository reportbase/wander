# The physics paper: the small items from the check of 22 December 2026, all done

`papers/reads-and-writes-physics.md` was read whole against `papers/reads-and-writes.md` (Tom: "Check physics paper").
The serious items were put right the same day (Tom: "Fix those first"). These 77 small ones were left, by section, and
**all 77 were put right on 24 December 2026** (Tom: "yes, work through the physics paper corrections"), each checked
against its run, its plan or *Reads and Writes* first; none was found wrong. They are kept, marked [done], as the
record of what was changed and why. Line numbers are the paper's before the fixes (commit e23e936). R&W is *Reads and
Writes*.

Where the fix differs from the one written here:
- The selected point, the clock (§4.1) and the even weight (§13.4) take the rulings made since (R1703, R1788, R1741,
  R1742).
- §1.1 keeps the rolling shape and the swept room, a sentence or two each, since R&W §9 does not hold them.
- §7.2 gives a reason for the bright bins' short coverage in 47 Tucanae only, the one `plans/spx-plan.md` records; over
  the 32 clusters none is given.
- The KiDS, tide and pole line (§13.4) states its sizes: KiDS within 0.6%, the tides and the pole inside their bands.
- References: twelve added. Authors, titles, volumes and years were checked on Crossref or arXiv; Poisson 1824 (cited
  through Stigler 1974) and the last pages of Fama and Mandelbrot are from memory; none was opened for this. The names
  with no year are said there to be named and not cited.

## Front matter

- [done] L42–47: "Start here (R1440) … This is the way into the world-of-cycles hypothesis of *Reads and Writes* (its "Start
  here"; essay 37)". R&W has no "Start here", and the hypothesis is separate, nothing in the paper resting on it
  (R1745). Fix: cut the last sentence, or say "bears on the separate world-of-cycles hypothesis (R1745)" and drop "its
  "Start here"".
- [done] L24 (and L341–342): "the read's finite capacity forces the selected point". R1703: the single vantage forces it;
  capacity, point and map come as one package. Fix: "the single vantage forces the selected point".
- [done] L8–9: "What is ours is the sorting." §13.1 and §13.4 name the separation of the K and N relation spaces as what is
  new in the series (R1658, R1666). Fix: "the sorting, and the separation §13 collects".

## Abstract

- [done] L119–120: "bounded by 2hv, the two paths' shares, at most 1 at their corner". True of the arc's h and v (amplitudes,
  h² + v² = 1). "Shares" is §2's word for the chord, where 2hv is ½ at the corner. Fix: "the two paths' amplitudes".
- [done] L150: "Reading and writing describe the observer, not the world." R&W §4: no thing reads, and a thing is a write
  (working wording). An observer whose acts these are is the older wording (R441). Fix: "This sorts what is known; it
  says nothing of what the world is made of."

## §1.1 What this paper is

- [done] L156–223: the section is one paragraph of 42 lines on shapes, traverses, rolling and swept rooms (L182–223) that R&W
  holds (§9, §10). The physics in it is the traverse and triangulation. Fix: keep L192–201, point to R&W for the rest.

## §1.2 Two tests

- [done] L240–242 against L248–249: "A quantity unchanged by k is a read where it is continuous", then "necessary for a
  reading and not sufficient". Fix: L240 "can be a read".

## §1.3 What crosses

- [done] L279–282: "proper integral, no ∞ declared … a completion, the one chart-free number … named π/2 in the angle's
  chart". Said five times in the range: L16–18, L137–139, L279–282, L403–405, L414–420. R&W §2 holds it. Fix: keep
  L413–420, a few words elsewhere.

## §1.4 Standings

- [done] L322–325: the list says "Every result is marked", but [reading] (used at L359, §8.1, §13), [measured] (§6.4.2, FRS)
  and others are not in it. Fix: define [reading]; make [measured] [data].

## §1.5 What follows

- [done] L334: "§12.3 reads four reproductions on measured data together". §12.3's table has five rows (FWD, ISO, GSC, VGT,
  GRH); its heading says four as well. Fix: five, in both.

## §2 The geometry, in brief

- [done] L383–385: "The whole law has one pole, at the standpoint", then "below the line the conjugate pole gives the rest".
  Fix: "one pole above the line, at the standpoint, and its conjugate below".
- [done] L406–407: "two laws told apart by the weight, as FWD found on LIGO's two detectors". R&W §12 and this paper's §9
  (L2025, L2085): the two detectors are buckets, and FWD tells how the paint falls. Fix: "two laws; FWD found both as
  paint in LIGO's samples (§9)".
- [done] L416–417: "Euler's split, exact in fractions to sixteen digits at forty terms". Recomputed: forty terms of each
  series give an error of 8·10⁻²⁷ (26 digits), twenty of each (forty in all) 1.8·10⁻¹⁴ (under 14 digits). Sixteen
  digits need 24 of each. No record of it in `runs/frm/`. Fix: "to sixteen digits at twenty-four terms of each".
- [done] L425: "Boosts: the same package with no total", without saying a pair under a boost is not a relation space (R1692;
  R&W §1's table). Fix: one clause.
- [done] L500: "lengths and extents" put in the geometry "scaling the world moves", against L103, L241 and L498–499 ("it
  gives extents, still unitless … Scaling the world moves nothing in it"). Fix: strike "and extents".

## §3. The dictionary

- [done] 508 "'None' means one standpoint reads it", against 513 (ωτ: none, though 540 says "a rate joins reads, so τ is held
  by no single read"), 517 and 519 (the turn left by joining two reads' maps: "none: read from directions", though 735
  says "absent from any single read"). Fix: "'None' means no amount is carried in; some rows take two looks."
- [done] 525 "height 2hv, foot h²". Two scales in one point: on the unit-diameter circle it is (h², hv) (physics.md §1's
  row), on the unit Bloch circle (h² − v², 2hv) (R&W §13: "(2ab, 0, a² − b²)"). Fix: "height 2hv, foot h² − v² (Born's
  weight h² its share of the diameter)".

## §4.1 Motion, from reads

- [done] 555–558 "The read's own clock is the trail of sweeps from one standpoint, counted by its sweeps and continuous in
  the heat each carries ... it passes equal heat each step and reaches the corner or the horizon". A read is one act
  with no duration and goes no part of the way (R1584, R1620), and is K places, not continuous (R1707); time is
  counted between acts, in cycles (R&W §5). Here "sweep" and "trail" do mislead as a motion. Fix: "What counts time on
  the read's side is the cycles, between acts (R1620). One rational slope composed with itself comes to the corner or
  the horizon exactly only when it is 1 (Niven)."

## §4.3 Time and the standpoint's phasor

- [done] 612 "the two reads were made independently" against 615 "Neither is read from a standpoint". They are measurements
  of two amounts. Fix: "two measurements".
- [done] 630 "across nine orders of magnitude": 8.4·10⁻¹⁷ s (pion) to 1.62·10⁻⁸ s (sodium) is 8.3 orders. Fix: "eight".

## §5.1 Aberration and Doppler

- [done] 673 "where a read and a write sit inside one formula". The other factor is a weighting of the paint, and the rest
  frequency an amount; neither is a write (R896, R1421). Fix: "where a map of directions and a weighting of the paint
  sit inside one formula".

## §5.3 Two boosts joined

- [done] 723 "the DHV's tanh of the read's sum", against 722 "a coordinate of a map between reads, not itself a read" (R&W
  §8: "The rapidity is no read"). Fix: "the tanh of the rapidities' sum".
- [done] 735 "Absent from any single read. One boost's fitted map has no rotation": a boost's fitted map already joins two
  looks. Fix: "Absent from any one boost."

## §5.4 Loops that come home turned

- [done] 760: the heading is [exact], but the section holds measured data (Foucault, three qubits, light, nuclear spins,
  hydrogen; 797–836). Fix: "[exact, data]".

## §5.5 A black hole

- [done] 851–852 "fixed by mass and spin (Kerr), with its horizon at 2GM/c² and the edge of its shadow at √27·GM/c²": both
  are the values for no spin. Fix: add "(for no spin)".
- [done] 854–855 "the brightness along each ray is unchanged on the way (Etherington 1933)": what is conserved is I_ν/ν³;
  near a hole the redshift changes the brightness. Fix: "unchanged but for the redshift".

## §6.1 The inverse square

- [done] the inverse square as the Cauchy's height is told three times in the range, 893–897, 903–907 and 1078–1089, and the
  faceless count of plain solid angle twice, 908–911 and 1109–1114. R&W §13 "Light" holds both. Fix: keep one of each
  and point to it.

## §6.4 opening and 6.4.1

- [done] 1055–1057 "It takes almost nothing to derive: one length turned evenly ... no V ... the circle's equation divided by
  its length ... A look is even because the turn is uniform". The evenness is the premise, not a reason, and the
  circle is the DHV's, at V = H (R1577, R1686; R&W §2 "What it rests on"). Fix: name the premise: "granted that the
  weight is the even turn's, a premise".
- [done] 1123 "A read of nothing would have no pick, a stage with no near or far". The selected point is the single vantage's
  forcing, never a thing's (R1703; R&W §3), and the stage is the same whatever is there; 1121 says so itself. Fix:
  drop the first half of the sentence.
- [done] 1126–1135: what a write is, stated as settled ("There is no write without a read first ... what a thing writes is
  its read recorded", "it has lost the face it was read with"). R1713 makes each such line provisional, and nothing in
  this range says so. Fix: one clause at 1126, "in the working wording, provisional (R1713)".
- [done] 1126–1127 "The DHV comes after reads, from reads; write geometry before them", against 1131 "There is no write
  without a read first". Fix: "write geometry needs no later reader" (which 1131 already has) and drop "before them".
- [done] 1151–1153 "continuous laws their limit". R&W §15 now says it holds for a write that adds an amount (a kick, this
  one) and not for a write that keeps a slot (ZNO). Fix: add "for a write that adds an amount". That the hypothesis is
  separate is already right here.

## §6.4.2 Read geometry reading gravity, and the two densities (from line 1201)

- [done] stale).** Line 1316 "not reached: radiation reaction, strong fields"; 1336-1337 "Not reached: ... radiation reaction
  (the double pulsar's Ṗ_b)"; and 1340 on says nothing of the second order by two pivots. Reached since: GWR (B1913+16
  0.99829, double pulsar 0.999977), PSL, TWP; R&W §13 lines 2055-2059, this paper's §13.2 table and lines 3269-3287.
  Fix: "(radiation since, by both routes: GWR, §13.4)" at both; one sentence at 1340 naming PSL and TWP.
- [done] Line 1376 "Exact cancellation stands. [measured: FRS]". FRS bounds the residue at ε < 0.14 (MICROSCOPE) and 0.94
  (Eöt-Wash) and killed the prediction of 0.1; that excludes neither exact cancellation nor a residue below 0.14. R&W
  §13 (2079-2083) claims only the bound. 1378 half-corrects it. Fix: "Exact cancellation is not excluded."
- [done] Lines 1319-1322 and 1334-1335 "A read sums what arrives", "read as the SHV reads it: the sum is of what arrives".
  R1632 and R&W §13 (2024): the sum is the payload's, never the read's; the table at 1212-1213 says so too. Fix: "The
  payload is summed as it arrives".
- [done] Lines 1250-1251 "Why the inverse square: the stage, which is why light falls alike" and 1282-1283 "no inverse square
  is put in", against 1092-1094 (the column premise is "equivalent to the inverse square ... the geometry does not
  supply it") and 1480 ("What it takes as given. The inverse square, as the column premise"). R&W §13 (1990-1991): the
  last step "is a premise". Fix at 1250: "Why the inverse square: the column premise, laid on the stage's directions";
  at 1283 add "(the column premise stands in for it, §6.4.1)".
- [done] Lines 1251-1255: equal fall is "Support of R1229's kind" for the stage, "Were it to fail, the stage reading would
  fail for gravity". R1695: no data settle the stage. It is hedged ("consistent rather than discriminating", "not
  derived", "Claude's reading"). Fix: "It is a premise of the play and no evidence for the stage (R1695)"; drop
  "Support ...".

## §6.4.3 One curve, the joins with no π, and the fine read

- [done] Lines 1400-1407 (GSH): the half-slope N/D (Van Oosterom-Strackee, tan(Ω/2)), and a closed surface "comes home after
  passing the horizon once"; the cap "reaches the horizon, a negative real number". For the slope N/D the horizon is Ω
  = π, so a closed surface passes it twice (plans/gsh-plan.md line 24: "passing the horizon twice ... with one wrap")
  and the cap's negative real is home with the sign turned (R&W §2: (0,1)(0,1) = (−1,0)). "Once" and "reaches" are
  right only for the quarter-angle slope tan(Ω/4), whose landing map D + iN is. Fix: name the slope ("the horizon here
  is tan(Ω/4)'s, D + iN its landing map").
- [done] Ripple said by three measures with none named: 1436-1437 "ripples by exactly 1/sinh(2πu) of its mean" (half-ripple;
  acs-plan.md says so), 1451 "an equal row's ripple is exactly 2/sinh(2πu)" (max − min; cdw-plan.md Q2), 1448 "about
  2e^(−2πH), 0.0037" (half-ripple again, called "the same"). All three are right as measures (checked). Fix:
  "half-ripple" at 1437 and 1448, "(max − min)" at 1451.
- [done] Line 1473: "its 2 : 3 a count the spins wrote". A count does not write and is not written (R896, R1421). Fix: "its 2
  : 3 a count of the spins".

## §6.5 The same share elsewhere, and where it breaks

- [done] Lines 1519-1524: two masses, a load and a source called "the pair" with a corner and an exchange, and "In each the
  share is a read". Each is an amount had alone, a bucket (R1681, R1692; R&W §1 "Not relation spaces"). The formulas
  are right. Fix: one clause, "the share's form only: two masses or a load and its source are buckets, not a and b
  (R1692)".

## §6.7 A drone's attitude in rational charts

- [done] Lines 1594-1599: the Euler chart near gimbal lock is set only against the MRPs, "about a million times worse". On
  the same flight (indoor_forward_7) one Cayley step is 8.9·10⁻⁵ rad off the exponential, more than Euler's worst
  there, 2.5·10⁻⁵ (runs/drn/gimbal.txt). Both numbers are in the section, never set together. Fix: add "(still inside
  one Cayley step's own 8.9 × 10⁻⁵)".

## §7.2 The error's shape, and what parallax already knows

- [done] Lines 1730-1738 repeat §6.1's "Near and far" and "Which sources pair" (917-933) and 1740-1746 repeat §6.5's first
  paragraph (1516-1536), same formulas, nothing added. R&W §13 "Light" holds ISX and PRX and the lens. Fix: one
  sentence with two pointers.
- [done] Line 1697 "Where the read's interval is finite it is the wider". Not in NGC 6397 at f 0.2-0.5: 0.701 against 0.735
  in ln d (runs/spx/spx.txt); true in every other bin. Fix: "wider in all but one bin" or "at f ≥ 0.5".
- [done] Lines 1692-1706 give the read's coverage only from f = 0.2 (SPX) or 0.5 (GCP) up. In the bright bins it is short:
  55.9% at f < 0.1 in 47 Tuc, 53.5% at f < 0.2 over the 32 clusters (the prior's 49.8% and 52.3%), against a nominal
  68.3%. The §13.2 row then says "at its nominal rate at every f". Fix: one clause naming the bright bins; why they
  are short was not looked into here.

## §8.1 A spin's directions

- [done] 1849: "FRS excludes it to 10⁻²¹". That is the galactic-centre row only (20.9 orders). The run (runs/frs/frs.txt)
  gives 19.2, 20.5 and 20.9 orders, and R&W §13 says "excluded by 19 to 21 orders of magnitude". Fix: "FRS excludes it
  by 19 to 21 orders of magnitude".

## §8.2 Which way, and the fringe

- [done] 1887–1888: "At a ≈ 0.24 the foil keeps 0.447 … On the duality circle the foil is on it". √0.24 = 0.490, not 0.447.
  The foil's own transmission is a = 0.226, √a = 0.475, and the plan (plans/duo-plan.md, "The gold foil's bar is 3.2σ
  below √0.226") records that bar as off the circle; its amplitude point is 0.85σ above. Fix: "The gold foil (a =
  0.226, √a = 0.475) keeps 0.447 ± 0.003 on the fringe panels, 3.2σ below the circle, and lies on it on the amplitude
  plot; the chopper (a = 0.242) keeps 0.243, inside."

## §8.4 Born's weight, Bell, entanglement

- [done] 1936–1938: concurrence "2s/(1 + s²) = sech(ln s), the read's heat per ratio at s". The density per ln s is s/(1 +
  s²) = ½ sech(ln s) (R&W §8), so the concurrence is twice it, as R&W §13 says. Fix: "twice the read's heat per ratio
  at s"; the bold heading may stay with "up to a factor of two".

## §8.5 The leftover phase round a loop

- [done] 1969–1990 with §11 2414–2459: the BWL and HOL runs (NV centre, half-wave plates, three nuclear-spin sets) are told
  twice at length, with the same numbers. R&W §13 has the short form. Fix: keep the result here in three or four
  sentences, the kills in §11, each pointing to the other.
- [done] tag of the section [classical] while 1969–1990 is run data; the paragraph's own [data; the share a reading] is
  right. Fix: "[classical; the runs data]".

## §9 Two detectors

- [done] 2126 (EXP, BXP): "a premise test of the same kind" and "the even weight on arriving directions is neither confirmed
  nor refuted here". The first reads as a test of the stage's weight, which no data settle (R1695). What is tested is
  whether the bursts' directions, the paint, come evenly under the exposure. Fix: "a test of the paint's evenness" and
  "whether the bursts arrive evenly is neither confirmed nor refuted here"; "the premise holds" (BATSE) → "the bursts
  are even under the measured exposure".
- [done] 2171–2172: "any exact pick at a locked pivot forces the stage", and the same in the title line 2163 and in
  2173–2174. False as written: √2 − 1 = tan(π/8) and √3 = tan(π/3) are exact, and their turns have finite order, so
  other laws survive. The statement just above (2169–2170) has it right: a rational slope other than 0 and ±1. Fix:
  "any rational pick other than 0 and ±1". Also "forces the stage": what is forced is the law that turn leaves
  unchanged, the invariance still assumed (the paper says so at 2173–2174).
- [done] 2176: the GBM words' "pole-ward excess of a few per cent, untested as exposure". EXP, told at 2126, tested the same
  4,441 bursts as exposure (half explained, killed). Fix: "tested as exposure above (EXP)".
- [done] 2176: the number-system paragraph (about 600 words) repeats R&W §5, "The Cauchy as a number system", which it says
  holds it whole. Fix: cut to the measured results and the kills.
- [done] 2185–2186 against 2461–2462: "the log filter … recovered as fast at one decade" (LIGO only: 76.5 against 77.5
  cycles); on KiDS the filter took 68 against 92, as §11 says. Fix: "about as fast on LIGO and a quarter faster on
  KiDS at one decade".
- [done] 2198–2199: "A finite read never recovered as fast" is contradicted by the next paragraph (one bit with a gear, 29
  cycles against 142). True only of reads whose write has no memory. Fix: "No finite read without a gear recovered as
  fast".

## §11 Where the sort failed

- [done] 2389–2391: "a Cauchy-like law is a turn's heat only where the turn can be named apart from the law's shape". A law
  met in data is paint, never the heat (R1695; R&W §12). Fix: "a Cauchy-like law shows an evenly turning play only
  where the turn can be named …".

## §12.1 What the sort changes

- [done] l. 2496–2499: "What is written in a joining is the thing that kept the earlier look and the step taken" states what
  a write is as settled. R&W §4 marks every statement of what a write is as provisional (R1713). Fix: add "(the
  working wording, R1713)".

## §12.2 Open

- [done] l. 2547–2548 (RWC run 3): "Recorded here, not in *Reads and Writes*". R&W now records it: §15 ("late reads at the
  speed of light break angular momentum by 4π(μ/M)(v_rel/c) an orbit, aimed reads lose only third order (RWC runs 3
  and 4…)") and the Closing's open questions ("The cycle without a shared tick (RWC runs 3 and 4)"). Fix: drop the
  clause, or say R&W §15 carries the short form.

## §12.3 Four reproductions, read together

- [done] l. 2553–2584: heading "Four reproductions", "Four tests run in the first week of December", "on four unrelated
  instruments", "in four unrelated fields" (l. 2591), but the table has five rows (FWD, ISO, GSC, VGT, GRH) and "Read
  together" leaves GSC out. Fix: say five, or name GSC as added after the four.
- [done] l. 2584 and l. 2600: "the precision promised (normality within 0.02…)" and "normality within 0.02" as a failed
  accuracy. ISO's killed prediction (G2, `plans/iso-plan.md`) was that e₁ is *not* normal (KS distance ≥ 0.02); it was
  killed because e₁ is within 0.014 of normal, as the table's own kill column says. That is not a precision that
  failed, and it weakens ISO's isotropy-against-normality split. Fix: "e₁ predicted far from normal and found within
  0.014".
- [done] l. 2659–2666 (SHR): "at every rational slope but the corner the share is irrational … The corner is the one slope
  where slope and share are both rational". Home, s = 0, has share 0. R&W §3: "only home and the nexus are rational
  (Niven; CBU run 6)". Fix: "every nonzero rational slope but the corner"; "home and the corner are the slopes where
  …".
- [done] l. 2683 (OCT): "23 on the simplex (a root a node, the line's chord rate, 0.178 a node)". The line's chord rate
  is (1 + √2)⁻² = 0.172 (SWD, §13.3); the simplex's measured 0.178 was predicted as 2.365⁻² = 0.179
  (`plans/oct-plan.md` l. 140), near the chord's and not it. Fix: "near the line's chord rate (0.172), 0.178 a
  node".
- [done] l. 2700–2703 (TTC run 1): "The 1,068 misses were of two kinds … In 993 grazing … In 97 the moment of contact fell on
  the tick's edge": 993 + 97 = 1,090. Per `plans/ttc-plan.md` l. 133–143 the 1,068 are 993 grazing and 75 classed
  apart; the 97 are those 75 plus the 22 `want` cases. Fix: "In 75" (or "97, counting the 22 `want` cases").
- [done] l. 2645–2646: Wildberger's "spread and cross are the read's two shares (*Reads and Writes* §1)". Spread and cross
  are b²/(a² + b²) and a²/(a² + b²), the arc's squared shares; R&W §1's shares are the chord's, a + b = 1, and R&W
  (§16) says only that rational trigonometry is π-free with no even weight. Fix: "whose spread and cross are a
  direction's two squared shares".

## §13.1 Three kinds of seam

- [done] l. 2864–2867: "Every corner in this paper (a pair's equal share, the median of a ratio, the K = 2 read's edge) is a
  thumb". A ratio's median is a paint's and need not lie at the corner (R1718; R&W §2: "'Median' with no owner named
  is the paint's"). Fix: "the stage's median of a ratio".
- [done] l. 2774–2775 (PLM): "the cycle is how a reader with one thumb comes to hold a thing at its corner". No thing reads
  and no reader is named (R1679, R1332); the thumb is what the vantage forces, not a reader's (R1701). Fix: "how a
  cycle comes to hold a thing at its corner".
- [done] l. 2766–2768 (PLM): "the field crowded in (purity 65%; …)" gives run 2's purity as a result without saying run 2 was
  killed on it (`plans/plm-plan.md`: Q3 killed, 64.61%; R&W §15 "runs 1 and 2 killed"). Fix: "(run 2, killed: purity
  65%)".

## §13.2 The seams found

- [done] 3110–3120 and 3080–3082, 3088, 3105: the Kind column uses "arithmetic, measured", "reading", "reproduction", "data,
  a bound", "N, meeting", which §13.1's three kinds do not define; GPD is N while EIS, CLS, RQF, CUB and TRC, the same
  dial against the same angle, are "arithmetic, measured". Fix: N for the five; say under §13.1 that rows marked
  reading, reproduction or data are not seams.
- [done] 3071 "memory in the write and capacity in the read decide", also 3151 (end), 3291, 3310. R&W §6 (1131–1134), R1699,
  R1700: recovery is the write's on either route, its gear and the slots it keeps among; the read's part is the layout
  and its cost. Fix: "the write's gear and the K slots it keeps among decide".

## §13.3 What each seam rests on

- [done] 3179–3180 "Collapse is the read–write cycle's write" rests on what a write is, provisional since R1713 (also 3120,
  "the outcome the cycle's write"; 3380, the world as "the record of its writes"). Fix: add "(the working wording,
  R1713)" once.

## §13.4 What the seams show, and the DHV's flaws

- [done] 3297–3298 KiDS, tides and the pole: "the read's median and slots meet it exactly". R&W gives a 0.6% miss for KiDS,
  and measured, not exact, agreement for the tide and the pole. Fix: "within their errors".
- [done] 3299–3301 the even weight derived from "Tangent addition and its small turn" does not name the premise put in,
  linear recombination (R1686; for three members R1741, R1742). Fix: one clause.
- [done] 3463–3464 "the turn closed into a ring, with K the word size". K is the count of slots, a word of log₂ K bits (R&W
  §3; R1648). Fix: "with K = 2ⁿ for a word of n bits".
- [done] 3473–3474 "the split and its corner (KAL) as the decision a read makes". A read decides nothing (R1679, R1701). Fix:
  "as where a read's capacity goes".

## References

- [done] ited with a year or number in the range and not in the list: Weisberg and Huang 2016 (3086); Hora and Buehler 1966
  (3428); Mandelbrot 1963, Fama, Klebanov (3385–3386); Poisson 1824 (3399); Gisin 2021, Del Santo and Gisin 2019
  (3356); Tsai et al. arXiv 2108.11483 (3340); arXiv 1708.08680 (3323); Tsagris and Alzeley (3439); Weyl 1929 (3183;
  only 1918 is listed).
- [done] Named without a year and not in the list: Poincaré, Reichenbach, Malament, Weatherall and Manchak (3363–3365, 3496);
  Barbour (3368); Pitts (3374); Ellis's evolving block, Smolin (3378); Brukner, Frauchiger and Renner, Rovelli,
  Lawrence, Markiewicz and Żukowski (3381–3382); Pulskamp (3396); Hestenes (3324); Neyman, Huber (3537). The debates
  were read from search summaries (3352), so either list them or say there that they are named, not cited.
