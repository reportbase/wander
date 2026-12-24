# BAF: rings of fluid that go back and forth, timed

*24 December 2026 (Tom: "yes, look for the published timings"). R1812's last sentence taken to published records. An
internal document (R1203). Nothing here is a ruling.*

## The question

A count that goes back and forth by itself is one of two things on parts made by us (`plans/pbc-plan.md`). Either no
whole count stands between the band's ends, and then its stays are even, or two do and both hold, and then it goes by
chance and its stays spread as much as their mean. ROF found quiet rings of fluid that go back and forth
(`plans/rof-plan.md`). None of the papers opened there gives how even the stays are.

## What counts, fixed before the search

- **What is wanted.** For one ring at one setting, the length of each stay at a count, or a record long enough to read
them off, or a stated law of the stays.

- **How many.** At least 8 whole stays at one count. Fewer cannot tell: with 5, chance looks even one time in twelve
(`runs/baf/law.py`).

- **The sort.** Spread over mean under 0.5, even. Over 0.75, by chance. Between, not told. With 8 stays chance passes
for even 3 times in 100, and even stays pass for chance almost never.

- **Known already, so no prediction.** ROF's ring E, 2 and 3 waves by turns about every ten revolutions; and F's three
even spans, a pattern over two ridges and not cleanly a count.

## The predictions

| | Prediction | Killed if |
| --- | --- | --- |
| P1 | In quiet, steadily driven rings (heated or two-layer) the stays are even: heat cannot pay for a wave (C4.23), so nothing is left to go by chance | more such rings sort as by chance than as even; not told with under two |
| P2 | In strongly turbulent fluid with two counts that both hold (rolls, waves), the stays are by chance, since the flow's own shaking is many failures at random | more sort as even than as by chance; not told with under two |
| P3 | Where stays are even, the count shows no dependence on the past at that setting; where by chance, two pasts give two counts for a time | one clear case the other way among those that say; not told with under two |

## What it can and cannot show

Even stays do not show that no count stands between the ends. A flow can have a beat of its own, as two waves together
do, and go by turns between counts that would each hold. So an even ring *fits* the first case and does not prove it;
a ring by chance *does* rule the clock out. P3 is there for that reason, and is the only one that bears on R1812
itself. P2 is expected from known work on turbulent rolls, whose stays are spoken of as random, so it is hardly a
test.

The physics is known, a paper that gives the numbers will have its own account of them, and nothing here is evidence
for the stage. No new number (R1698).

The search: published papers, their text and tables, and figures only where the stays can be read off. The rings of
fluid first, then any fluid whose count goes back and forth, told apart.

## Run 1, 24 December 2026: none of the three can be told

Searched the same day, about a dozen web searches and some fifteen papers opened or tried. No paper found gives the
lengths of eight whole stays at a count in a ring of fluid, or a record from which so many could be read off, or their
law.

| Fluid | What is given | How far it was read | By the rules above |
| --- | --- | --- | --- |
| A heated ring, thick liquid, rigid lid (Früh and Read 1997) | an "attractor switching flow, where the dominant wave number switched at irregular intervals between two possible wave numbers" | the abstract, in a catalogue; the paper could not be had | words, no numbers: not told |
| ROF's ring A (von Larcher and Egbers 2005) | between 2 and 3 waves, a breakdown "observed several times" and "apparently non-periodic which must be subject to further analysis" | the text | words: not told |
| ROF's ring E (Vincze and others, arXiv 1309.0321) | about ten revolutions a turn; no spread, and no picture of it | the text | not told |
| ROF's shallow ring L (Rodda and others 2021) | "sporadic transitions" from 3 to 4 and back; one picture, a few stays | the text and its Fig. 4a | too few: not told |
| Turbulent convection, one roll and two (Xi and Xia 2008) | the time between changes "has an exponential distribution" | the abstract | by chance, on a stated law |
| Computed jets with noise put in, two and three (Bouchet, Nardini and Tangarife, arXiv 1602.02879, Fig. 1.3) | one picture; the authors call the stays Poisson | the text; stays read off by eye (`runs/baf/jets.py`) | six whole stays at two jets, spread 0.50; nine if visits of 10 to 30 units count, 0.91. The sort turns on that, so not told |

| | Outcome | |
| --- | --- | --- |
| P1 | Not told | no quiet ring with numbers. The words found go against it: "irregular", "non-periodic", "sporadic", and none says even |
| P2 | Not told | one, as said, and two were asked |
| P3 | Not told | ring A's changes between 2 and 3 are non-periodic and the past does not tell there, which leans against it; but a word is not a sort. The computed jets show both a band and changes by chance, as said, but with noise put in and too few stays |

## What came of it

- **The rings of fluid are not shown to be like clocks, and the words lean the other way.** After ROF I offered that a
ring at two and a half goes from one count to the other. PBC says what that would look like where many must fail
together: even stays. Nothing found says even.

- **A word cannot settle it.** On PBC's rings with no whole count between the ends, the stays spread by 0.64 of their
mean where only 400 acts are taken together. A reader would call that irregular too. It takes the numbers.

- **The authors do not agree on what the two counts are.** Früh and Read call it switching between attractors, two
that hold. Von Larcher and Egbers say of 2 and 3 that they "do not form separate basins of attraction", which is
nearer to none holding.

- **P1's reason was wrong, whatever the rings do.** I argued that heat cannot pay for a wave, so nothing is left to go
by chance. But a flow can be irregular of itself, with no heat and nothing shaking it. ROF had already seen that these
flows are unsteady of themselves. So uneven stays in a quiet ring would not show heat at work, nor that two counts
hold.

- **One more quiet band that does not wear, not looked for.** In a turning ring of water with a jet driven by a lid
(Anoop and others 2026), two counts of waves can be had at one setting by the past. Held near the ends of that band
for over 100 turns of the lid, the count never changed by itself. Those authors say that an earlier jet, driven by
pumps and noisier (Sommeria and others 1989, not opened), did change between neighbouring counts by itself. That is as
R1812 has it, but two tanks that differ in much else are no test.

What would settle it is a record of one ring at one setting, long enough for eight stays: about 160 revolutions in
ring E, if its ten hold. Such records may well exist unpublished. Nothing here is evidence for the stage, and there is
no new number (R1698).
