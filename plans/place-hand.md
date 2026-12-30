# How much a hand's error spoils the aid that places the white

30 December 2026 (Tom: "yes, measure the hand's error"). Engine work, no test of a claim, and no evidence about the world.

**What is measured.** The games page's aid (`plans/place-white.md`, `papers/pool-engine.md` §11) finds the power and the height that
leave the white at a wanted place, for the player's aim. The game plays that strike exactly, with no slip, so its counts are of a
perfect hand. Here each strike found is played again with slips. A slip is a bell's draw, one each for the aim, the
power as a share of itself, and the height struck as a part of the white's radius. Three hands, put in, not measured on people (the
aims are those of the games' computer players at levels 5, 4 and 3):

| Hand | Aim | Power | Height |
| --- | --- | --- | --- |
| Fine | 0.15° | 2% | 0.02 |
| Fair | 0.4° | 5% | 0.05 |
| Loose | 0.8° | 10% | 0.10 |

**Tables.** As in the count before: made-up tables of one to four balls, and the six pool games part way through, each place the end
of a shot drawn by chance (the chance shot). Seeds not used before. Only places the aid reaches within one ball's width with no slip are played with
slips, 12 draws to each. The fair hand's three slips are also tried one at a time. The chance shot gets the same slips, to tell
whether the aid finds strikes more easily spoilt than others that reach the same place.

**Expected, written before the script was run.**

1. The fine hand leaves the white within one ball's width 70 times in 100 on the made-up tables, give or take 10.
2. The fair hand within one 30 and within two 55, each give or take 10.
3. Of the fair hand's three slips alone, the power's does the most harm, by the count within one width.
4. With two cushions or more the fair hand is within two widths no more than half as often as with none.
5. The aid's strikes are spoilt about as much as the chance shots: within 5 in 100, fair hand, two widths.
6. In the pool games the fair hand does worse than on the made-up tables, more balls being in the way.

**The rule.** The aid is called of use to a fair hand if that hand leaves the white within two widths at least half the time
on the made-up tables.

## The run

30 December 2026: `runs/place-hand/run.mjs` (`made 21 700`; `nine,eight,one 22 30`; `bank,straight,carom 23 30`), added up by
`sum.py` into `out.txt`, on the games page as merged in games #534. **A first run was thrown away.** Its numbers by chance went round again after
some 10,500 draws, a product too large for exact arithmetic, so tables could come twice. The generator was changed and the run made
again with other seeds; the predictions above were not touched. The first run had been looked at. It said nearly the same.

Times in 100, over places the aid reaches with no slip (130 of 148 made up, 148 of 167 in the games):

| Hand | Made up: within one width, two | The same shots by chance | Pool games: one, two |
| --- | --- | --- | --- |
| Fine | 73, 86 | 76, 88 | 80, 90 |
| Fair | 48, 67 | 49, 70 | 64, 80 |
| Loose | 27, 49 | 27, 49 | 49, 67 |
| The fair hand's aim alone | 62, 76 | | 77, 88 |
| Its power alone | 79, 92 | | 82, 93 |
| Its height alone | 75, 88 | | 80, 92 |

The fair hand on made-up tables, by what the white meets after the first ball: nothing 71 and 90, one cushion 56 and 74, two or
more 29 and 51, another ball 25 and 41. A place is one table played 12 times, so the figures for 130 places are good to about 4 in
100, and those by kind (25 to 39 places) to about 8.

1. Held: 73.
2. Missed, both halves, the hand doing better than said: 48 and 67.
3. Missed: the aim's slip does the most harm, though it is the one the aid does not set.
4. Missed: 51 against 90, a little over half.
5. Held: 67 against 70.
6. Missed: the games do better, 80 against 67 within two.

**By the rule it is of use to a fair hand**: within two widths 67 times in 100 on the made-up tables.

**What it says.** The aid's strikes are no more easily spoilt than others that reach the same place. A cushion or two, or a second
ball, spoils more than the hand's size does. The aid looks for the strike nearest the place, and of two about as near it does not ask
which stands a slip better: that is not tried. The sizes of the slips were put in, so nothing here is about people.

**The counts of the aid itself, made again.** The made-up tables of `plans/place-white.md`'s last part were drawn with the same poor generator.
With the new one: 141 of 159 places within one width and 156 within two (162 and 179 of 185 before); with no cushion or second ball
met 29 and 30 of 30; of 194 places drawn anywhere 106 and 144. The older engine scripts that share the generator (ENG, PEB) draw a
few hundred numbers each, far short of where it repeats. TRV's check of its shares in 10,000 cases does go round, so its cases are fewer than it says.
