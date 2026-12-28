# *Reads and Writes in Physics*, read cold: section 8

28 December 2026 (Tom, asked whether to read it next: "yes"). `papers/reads-and-writes-physics.md` as it stood at
2a616160, lines 2061 to 2297: the qubit, the duality relation, weak values, Born's weight and a Bell test, Berry's phase
and Faraday rotation. What stands before it was read already (`plans/physics-cold-1.md` to `plans/physics-cold-9.md`),
and §9 on is to follow. Two Claudes that had not seen the work read these lines too, one §8.1 and one the rest. My list
was made first and was not shown to them. Each point was then checked in the paper, in the runs' own plans and outputs,
or by calculation (`runs/physics-cold/tenth.py`, its parts named in brackets). Line numbers are the paper's as it stood.
There are 45 repairs. None of them moves a ruling, so no wording is offered for one. Nothing in the paper was changed by
the reading. The repairs were made the same day, below.

**In short.** The identities stand, and the figures are nearly all as the runs have them. Three statements are wrong in
themselves. The factor of two between two weights on a chance is put to the half angle, and it is Born's square (row 1).
The slope is taken from a state written over its own direction, where it is 0 (row 3). And a source's angle is said to
slip by one half turn where it slips by about four (row 41). Several hold only on a condition that is left out: the weak
value's Cauchy (row 27), what two spins keep when a frame is lost (row 28), half the solid angle (row 37). And at least
twelve killed predictions are not told, or told as something else: of DUO one, of BNT six, of TSR and TSH four, of BWL
one (rows 24, 31, 34, 38); two of BNT and two of FRD are named and not explained (rows 30, 42). On the raw time tags the
straight line fitted better than the cosine, which the paper calls a test "not made". Neither fits, and Dehlinger and
Mitchell's scans, which were fit for it, do tell the two apart as the paper says.

## Repairs to §8.1: the qubit (22)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 2167 | "The factor of two between the sweep and Jeffreys's prior is this section's half angle." Halving an angle leaves an even spread even, so no half angle parts the two. Jeffreys's law is the even turn of the amplitudes; the other is the even turn of the chances themselves, whose slope (1 − p)/p is the square of the amplitudes' slope [13]. So the factor is Born's square. By the paragraph's own last lines the stage on a spin is Jeffreys's law, which it sets against "the sweep". | As drafted. |
| 2 | 2167, 2169 | "The sweep" is two laws: over the amplitudes and over the chances. 2169 puts "the half-angle Cauchy" on the bit and then lists "Jeffreys's arcsine and the sweep" as two other weights; on p the first is Jeffreys's. | Name each by what it is even in. |
| 3 | 2155 | "Writing the state α\|n⟩ + β\|−n⟩ for the measurement along u, t = \|β/α\|." n is the state's own direction, so written so β is 0. It is over the measurement's ends, ±u, that β/α is tan(θ/2) [14]. | "Writing the state α\|u⟩ + β\|−u⟩ over the measurement's two ends". |
| 4 | 2068 to 2069 | "A turn of the state by 2π gives −ψ." In the paragraph's own angle θ a turn by 2π gives ψ back and one by π gives −ψ. It is the Bloch point, the spin in space, whose turn by 360° gives −ψ [1]. | As drafted. |
| 5 | 2068 | "Born's rule is the point's foot, h²." The foot of (2hv, 0, h² − v²) is at h² − v². h² is the foot's share of the diameter, as §3's table has it. | As drafted. |
| 6 | 2162 to 2164 | "It does so here too", with Gleason for the witness. His theorem needs three or more dimensions, which is said, and a qubit has two, which is not. There other weights pass: (1 + (n·u)³)/2 adds to 1 over every pair of ends and is not Born's [8]. That chances add over outcomes is his premise and is not named. | Say all three. |
| 7 | 2085 to 2086 | "Only the corner, the median at \|ζ\| = 1, is kept by both." So is the exchange, as 2133 says. | "The corner and the exchange". |
| 8 | 2074 to 2075 | "Entanglement, Bell's theorem and measurement are not touched here." The section has a CHSH value on an entangled pair at 2100 and measurement in nearly every paragraph. | Cut; §8.4's own closing says what is not explained. |
| 9 | 2169 | "The state moves continuously over it until the next measurement." "It" is the ring with the phase held, and a state moving by itself mostly leaves it [16]. "Parties" are members since R1823. | "Moves over the sphere, along one ring only where the phase is held"; "members". |
| 10 | 2070 to 2072 | "Many rings, one for each phase": R1839 has a phase and its opposite as one ring. | Add it. |
| 11 | 2167 | "The sweep is the read's unit (§2)." §2 has the thumb as the read's unit and the sweep as the whole. | "The sweep is whole and not divisible (§2); the bit is the write's unit". |
| 12 | 2153 to 2154 | "R1624's two facings count the same hemisphere in the full angle" cannot be followed without the record, and a facing has been a member since R1744. | Cut. |
| 13 | 2093 | "Every place quantum mechanics turns a ratio … by arctan holds in slopes." The run says every place it tried, and the paragraph ends with three it did not. | "Each place tried". |
| 14 | 2101 | "All against the angle forms to 10⁻⁴⁰." The CHSH values were checked against exact numbers and not against the angle form. | "All but the CHSH values, which are exact". |
| 15 | 2090 to 2091 | The killed R4 is told, and then "post hoc KS clean": the twelve p-values run from 0.028 to 0.82, three of them under 0.05. "A phase turning evenly" has no width unless it also fades (§4.3). | Give the range, "not counted"; "turning evenly and fading". |
| 16 | 2145 | "Random orientations leave a polarization √(8/(3πN))." That is the mean, for many. For two it is 0.667 against 0.651, and single draws scatter by two fifths of it [15]. It was got by simulation, under a heading that says exact. | "On the mean, for large N"; [simulation] for it. |
| 17 | 2145 to 2146 | "A faceless state is faced things summed." It can be written so, in more ways than one, and need not have come so: half of an entangled pair is the same state. §6.4.2 says "a decomposition" of the pull. | "Can be written as". |
| 18 | 2130 to 2131 | "As Student's t the two are the laws with one and two degrees of freedom." The second is so at scale 1/√2. | Add it. |
| 19 | 2156 to 2158 | Bloch 1946 is cited for the slope as the amplitudes' ratio. His paper is on nuclear induction; I could not check that it has it. Majorana's 1932 does fit. | Majorana alone. |
| 20 | 2066 to 2167 | θ is the state's own angle at 2066, a mixing angle at 2098 and the Bloch angle, twice the first, from 2140 on. The slope is s, ζ, t and η by turns, and nowhere is it said that \|ζ\| and t are s. | Θ for the Bloch angle; one line that names the slope's letters. |
| 21 | 2077 to 2214 | That Born's weight is the heat at one slope is told as a finding in six places: 2077, 2107, 2121, 2138, 2150 and 2213. The half angle's layout is told at 2138 and again at 2150. | Tell it once, at 2077, and point to it. |
| 22 | 2161 to 2165 | The passage on classical physics, general relativity "a flaw named" and the SHV's gravity is §13's, and says nothing of a qubit. | A pointer to §13; R1626's point kept in a line. |

## Repairs to §8.2 to §8.6 (23)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 23 | 2180 to 2182 | The slits' counts are not the fringes' own photons. They are from separate runs that imaged the slits, taken to be lit alike, and the second pair is the ghost arrangement. "Short by the source's coherence" is a reading; nothing measured it apart. | Say so. |
| 24 | 2188 | "The thinnest gadolinium foils fall below √a." They are the ones that let least through, 0.5% and under, so the most absorbing. They killed the prediction for the foils (DUO, D1), 4.5 errors low, which is not told. | As drafted. |
| 25 | 2183, 2188 | "Read from their figure", "which the paper ascribes". The paper was never to hand: the figure and the account of it are from Rauch's slides of 2013. | Say so. |
| 26 | 2183 to 2188 | √a and a are of the fringe's amplitude and the circle is of its contrast. How one gives the other, 2√a/(1 + a), is left out, and "3.2σ below the circle" cannot be checked without it (0.729 against 0.776) [10]. | Give the one step. |
| 27 | 2194 to 2196 | "Under a uniform turn of the post-selection it follows the Cauchy." So it does if every setting counts alike. Counted by the runs in which the post-selection succeeds, the law is (2/π)/(1 + x²)², which has a mean and a spread [2]. The run has it (WVR, P2) and the paper does not. | As drafted. |
| 28 | 2203 to 2204 | "Two copies twirled together keep only their overlap." So it is where every turn is averaged over. With the phase reference alone lost, which is what the lines before it are about, two pairs with one overlap come out different [3]. n₁ and n₂ are not introduced. | As drafted. |
| 29 | 2223 | "The read's share at v = 0.965 gives 2.729." S and v are from the same four correlations, so that they agree is nearly arithmetic [4], and no test. | "Which only says it back". |
| 30 | 2224 | "Killed by my set-up. One visibility for all four …" does not say that these were two predictions, nor by how much: χ² 40.1 on 3, and shares up to 7.9 errors off. That the detection loophole is the cause is what the plan says can be, not what was found. | Say all three. |
| 31 | 2228 to 2230 | "The correlation's shape, cosine against line, not made." Six predictions were killed there (runs 2 and 3), and the line fitted better than the cosine: by 2,136 in χ² in the first, and on 10 of 12 curves in the second. Neither fits. "Binomial scatter" is so in blocks of 1 s and less; at 4 s it is a third wider. | As drafted. |
| 32 | 2245 to 2246 | "The read's heat map … is then the map of entanglement and of the Bell maximum." Of the first it is, but for a factor 2. The second rises with it and is not in proportion: at s = ¼ the one has 47% of its height and the other 25% of its gain [6]. | "And the Bell maximum rises with it". |
| 33 | 2247 to 2248 | "Wootters' and Horodecki's forms … to 2·10⁻¹⁵." Wootters's for a pure state is; his general one agreed to 3·10⁻⁸. | "Wootters's for a pure state". |
| 34 | 2255 to 2257 | TSR and TSH "looked for the corner in the measurement settings and found it forced only where …". They foretold it always, and four predictions were killed. | Say it. |
| 35 | 2220 to 2245 | v is a member of the pair, then the visibility in a Bell test, then the smaller Schmidt weight's root; V is a visibility in §8.2 and 2hv in §8.3. | w for the Bell test's visibility; 2hv written out in §8.3. |
| 36 | 2211, 2214, 2216 | "Not read from one (no-cloning)": what stops it is that one measurement leaves one outcome; no-cloning stops the way round it. "The conflation of R1540" and "neither is the identities' cancellation" answer what a reader here has not been told. | "One measurement leaves one outcome, and a copy cannot be made"; cut the others. |
| 37 | 2265 to 2269 | "The geometric one is half the solid angle." For a spin ½. For light, whose coiled fibre is the first experiment named, it is the whole [5]. "The same taken twice as slowly" needs slowly enough to begin with, and an apparatus twice the size does nothing to a spin's energy times time. | As drafted. |
| 38 | 2280 to 2284 | The quarter turn at every purity was put to the test over 14 phases and killed (BWL, B9), by one 5.9 errors off; the "0.13 to 1" is the twelve of one experiment. On light the visibility held there and one phase of the 14 lay 7 errors off. This is told in §11 and here only as what held. "Both" is not so of either experiment: the one gave the phases, the other the visibilities. And at purity 0 there is no fringe and no phase [7]. | As drafted. |
| 39 | 2282 to 2283 | "Elsewhere it failed or was not decided." Two experiments' loops, 54 phases, passed away from the quarter sphere too, on errors that are wide. | As drafted. |
| 40 | 2277 to 2278 | "Tested as such, on Leek et al.'s qubit it holds at 1%." It was read there for the solid angle, by errors ten times the scatter. On the scatter the slope is 1.013 ± 0.003, five of its own errors from 1 and within what the figure's axes allow. The test of the share as such was the NV centre's, which was killed. | As drafted. |
| 41 | 2294 to 2296 | "Slipped by π across the band's gap." The angle there falls short by about four half turns [17]. One channel alone lies past the gap. The full fit's −711 has its amplitude change sign there; held to one sign it gives −649, hardly worse (χ² 119.2 against 115.8). So how large that source's measure is, is itself not settled. | As drafted. |
| 42 | 2293 to 2297 | "F3 and F4 killed" says nothing to a reader. F4 is that the angle's own line fits: it does on 5 of the 15, though the measure it gives is right on 14. F3 is that partings go with poor fits: two of three, where four in five was asked. | Say them. |
| 43 | 2291 to 2294 | "The turn alone, no amount" gave the measure. The sizes of Q and U still set which channels are kept and how each is weighed, and the 10⁻¹⁴ is with those weights held. | Say so. |
| 44 | 2292, 2068 | Anderson et al. (2016) is not in the references of this paper (it is in *Reads and Writes*'); Euclid III.20 has no entry and needs none. | Add the first. |
| 45 | 2167, 2169, 2173, 2192 | Four lines are not wrapped to the paper's width, two of them whole paragraphs. | Wrap. |

## The passages, as they would stand

**The qubit's first paragraph (rows 4, 5, 8, 10 and 20).**

A qubit's state is a ray of two amplitudes. With the phase between them held it is a ray with real amplitudes h and v, a
direction [h : v], at θ in the dual hemispherical vantage's angle: a read, whose slope is s = v/h. (Below, ζ is the
slope with its phase, so |ζ| = s, and t is the same slope for a spin.) Its Bloch point is at Θ = 2θ, (2hv, 0, h² − v²),
the 0 the phase held: the point at twice the angle (Euclid III.20), in the slope the doubled turn (1 + is)/(1 − is).
Born's weight is h², the foot's share of the sphere's diameter. Orthogonal states are antipodal on the sphere. A turn of
the Bloch point by 360°, the spin turned once round in space, takes the ray half round and gives −ψ, and a second brings
ψ back. The complex ratio ψ₁/ψ₀ is the sphere's stereographic chart; a pure state lies on the sphere and a mixture
inside. How one pure state stands to one other is one number at any phases; all of them together take two. From a home,
h and v stand on many rings, one for each phase and its opposite, sharing the home and the one place across from it
(R1839; *Reads and Writes* §13).

**Two weights on a chance (rows 1, 2 and 11; the second half of 2167).**

The sweep is whole and not divisible (§2); the bit is the write's unit. On the spin's stage the play names the sweep's
two ends, the poles along u, and a measurement records one of them. A chance p and its complement can be weighed evenly
in two ways. Even in the turn of the amplitudes (√p, √(1 − p)), which is the spin's stage, it is Jeffreys's arcsine
prior, Wootters's statistical distance made a measure (1981): 1/(2π cosh(L/2)) in the log-odds L = ln(p/(1 − p)). Even
in the turn of the chances (p, 1 − p) themselves it is dp/(p² + (1 − p)²) but for a constant, and 1/(π cosh L). They are
one law at two scales, and the factor of two is Born's square: the chances' slope (1 − p)/p is the square of the
amplitudes'. The first pays a root where the second is rational in p. The area of the Bloch sphere is a third way, and
gives p evenly (Bayes and Laplace).

**The most absorbing foils (rows 24 to 26).**

The fringe's amplitude and its contrast differ by the light that comes through: an amplitude √a is a contrast 2√a/(1 +
a), which is 2hv. The prediction for the foils was killed by the most absorbing, of gadolinium, which let through 0.5%
and less: two of them lie 4.5 errors below √a. Rauch's slides of 2013, from which figure and account are both taken, put
it to uneven thickness; the paper itself was not to hand (DUO).

**The weak value's law, and what a lost frame keeps (rows 27 and 28).**

If the post-selection is turned evenly and every setting counts alike, the weak value follows the Cauchy at ⟨σz⟩ +
2hv·i, a read laid by the turn, its point the state's Bloch point. Counted instead by the runs in which the
post-selection succeeds, it has a mean, ⟨σz⟩, and a spread, 2hv (WVR). […] Two spins that lack the whole frame, every
turn averaged over, keep only their overlap, (1 + n₁·n₂)/2, n₁ and n₂ their Bloch directions; with only the phase lost
they keep more.

**The raw time tags (row 31).**

**On the raw time tags** (Weihs's Zenodo record). In blocks of a second or less the counts scatter as counts do, with no
heavy tail; over 4 s a slow drift shows. The correlation's shape, the cosine against the line, was put to these scans
twice, and six predictions were killed. Neither shape fits, the line the less badly, for the scans were not taken for
it: in one kind the two settings stand half a period apart, and the other mixes arrangements. They say nothing for
either shape.

**Berry's phase (rows 37 to 40).**

Taken slowly enough, a spin ½ carried round a closed loop of field directions comes back with two phases (Berry 1984).
The geometric one is half the solid angle the loop encloses (for light, the whole of it), and depends on which
directions were visited and nothing else: the same taken twice as slowly, or in a field twice as strong. The dynamical
one, energy times time, moves with both. […] On Leek et al.'s qubit (§5), read for the solid angle, the slope is 1.013,
on axes good to 1%; the share as such, put to an NV centre, was killed. A mixture of purity r gives a fringe that holds
both states' phases, each weighted by its click share (Sjöqvist et al. 2000). Where the loop encloses a quarter of the
sphere the phase should then be a quarter turn at every purity but 0, and the visibility r. The visibility was so on
light, in all 16 series within 3 errors (Ericsson et al. 2005), and on nuclear spins (Ghosh and Kumar 2005). The phase
was so on Du et al.'s (2003) twelve, from purity 0.13 to 1, within 2°; but the test, over 14 phases, was killed by one
of another experiment, 5.9 errors off, and on light one of 14 lies 7 errors off. Away from that quarter, two
experiments' loops passed on wide errors, and light and a third experiment's spins failed point by point.

**Faraday rotation's miss (rows 41 to 43).**

One rotation measure fits 15 of the 25 sources analysed, and on 14 of them the angle alone gives it, at a median 0.19σ
from the full fit. The sizes of Q and U enter only in which channels are kept and how each is weighed; with those held,
dividing by the total intensity moves the angle's measure by 10⁻¹⁴. Two predictions were killed: a straight line in λ²
fits the angle to its stated errors on only 5 of the 15, and of the three sources where the two routes part one is well
fitted. That one is the angle's own catch, a turn read between samples being fixed only to whole half turns. A single
channel lies beyond the band's gap, and across it the angle lost about four of them (−158 rad m⁻²). The full fit's own
value there is not settled either: −711, or −649 if the amplitude keeps its sign.

## Seen on the way, outside these lines

- `plans/duo-plan.md`, "foils thin enough for a < 0.005": the same slip as row 24, for a dated note.
- `plans/frd-plan.md`, "unwrapping … slips by π", and its call that the full fit is anchored: a dated note (row 41).
- *Reads and Writes*, near 5404: "held at 1% on Leek et al." of the share, as in row 40; and that the angle gives the
  measure on 14 of 15 with F4's kill untold. The Bell test's lines there are right already.

## Set aside

- That the 0.19σ takes two fits of the same data for independent, and so makes their parting look small. True, and it
  was the plan's rule; the 14 of 15 does not hang on it.
- That "by keeping the loop and changing the rest" does not suit the coiled fibre. One reader has it from memory and the
  paper could not be opened.
- That SML's first printing of a kill, a fault of the algebra program, should be told here. It is in the plan.

## Read and found to stand

Worked again, by me or a reader: the Bloch point and its doubled turn; the two even spreads of a qubit and their
medians; the overlap of two slopes, 4V²/(Δ² + 4V²), and the CHSH values 82/29 and 2√2 [12]; the plane's two laws, with
√3, 1 and 1.5538; ½ in every direction over all orientations and on 2, 6, 12 and 20; the three weights on p [9]; V² + P²
≤ 1 and sech; the two slit pairs' 0.997 and 1.000 [11]; the weak value's formula [2]; the linear share's bound of 2; the
concurrence, the Bell maximum and the Bloch length; the cone's v². Read against the outputs: every figure of WVP, DUO,
BNT, ENH, HOL, BWL and FRD that is not in the tables; the 19 to 21 orders.

Not checked: the cited works in the original, but for what the runs' plans quote; the runs' data against their archives,
except Anderson et al.'s table, fetched again for row 41 (its header carries a new date, so its sha256 differs from the
plan's).

## What was done

28 December 2026 (Tom, asked whether to make the 45 repairs: "yes, make the 45 repairs"). All 45 are made. Otherwise
than listed or drafted:

- Rows 1 and 2: the two weights stand in a paragraph of their own, after the one on the sweep's named ends.

- Row 9: "parties" are members in this paper; the ruling's own words in SPN are left.

- Row 20: χ for the mixing angle, so that θ is the ray's alone, but for one place in §8.2, where it is another paper's
and said to be.

- Row 21: Born's weight at one slope is told at QRC. What each later passage adds to it is kept.

- Row 44: Euclid has no entry, as listed.

- Outside the lines: §11 had Leek et al.'s as the one experiment where the share holds as stated; it now says what was
read. *Reads and Writes* §13 and C13.3 are in step, and DUO's and FRD's plans have dated notes.
