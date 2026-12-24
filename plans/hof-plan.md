# HOF: handed or found, sorted blind

*24 December 2026 (Tom: "yes, test it on a mix of handed and found"). R1811 tried on systems Claude did not pick. An
internal document (R1203). Nothing here is a ruling.*

## Why blind

The two systems of `plans/sixth-system.md` were both found ones, both picked by the one who sorted them, and one was half
known. A rule tried so can hardly fail. Here someone else picks, and the sort is written down before the answers are seen.

## How it is done

1. A separate agent, told nothing of R1811, picks twelve physical systems that have a whole count, some whose count stays
   when an amount is changed and some whose count moves, and does not say how many of each. For every one it finds a
   published source and writes the answers in a file. It hands over only a neutral account: what is counted and which
   amounts were changed.
2. Claude sorts the twelve by R1811 from the account alone, and commits the sort.
3. A second agent, also told nothing of R1811, is given the same account and asked only whether each count moves. It is
   the control: it says whether the rule tells more than plain knowledge of physics does.
4. The answers are opened, their sources looked at, and both sorts scored.

Nothing about living things (R1747), nothing whose count people choose, and none of the seven systems already used.

## What the rule says beforehand

- **Handed**: the count is a whole number already in the law. It stays when the amounts are changed, though it may wash
  out.
- **Found**: the count is what one amount is to another. It moves when they are changed.
- For a found one, which two amounts, in a line.
- "Cannot sort" is allowed, and counts as a miss for the rule, since a rule that cannot be used has not held.

## Kill

- **H1, the sort.** Killed if three or more of the twelve are wrong or cannot be sorted. Tossing a coin gets two or fewer
  wrong one time in 52 (79 in 4,096).
- **H2, the two amounts.** Of the found ones sorted rightly, the amounts named are the ones the source names in at least
  two thirds. Killed otherwise.
- **H3, two kinds are enough.** Killed if any system has a count that is neither: one that does not move with the
  amounts and is not a whole number in the law either.
- **The control** kills nothing. If it does as well as the sort, the rule describes and does not help to foretell, and
  that is to be said.

What this can show is whether R1811 can be used by someone who has not seen the count. It is known physics read, and no
evidence for the stage (R1698).

## The sort, written before the answers are opened

The account handed over, in short, and what R1811 makes of it. "Knew" is how much of the answer Claude knew beforehand:
the agent picked, but Claude has read much physics, so the sort is not wholly blind.

| | System, and what was changed | Kind | The count will | The two amounts | Knew |
| --- | --- | --- | --- | --- | --- |
| 1 | Corners of the bent jet round Saturn's pole; the seasons' sunlight | found | **stay** | the way round the pole, the length of one bend | yes |
| 2 | Water molecules round a zinc ion; warmth, strength of the solution | found | **stay** | the ion's size, a water molecule's | mostly |
| 3 | Lobes of a drop on its own vapour; size, warmth, liquid | found | **move**, with size | the way round the drop, one ripple's length | partly |
| 4 | Turns of the phase round a ring of cold atoms; cooling rate, holding time | found | **move** with the rate, not the holding | the way round, the length that settles together | partly |
| 5 | Streaks of small grains in a drum; its speed | found | **move** | one turn's time, one slide's | no |
| 6 | Tantalum atoms in a cluster of 1T-TaS2; warmth, thickness | handed | **stay** | | yes |
| 7 | Pulses in a ring laser; pump power up and down | found | **move**, up and down differing | the power put in, what one pulse carries | yes |
| 8 | Wedges round the axis of a small metal particle; its size | handed | **stay** | | yes |
| 9 | Cracks in a burst balloon; the stress | found | **move** | the energy stored, what one crack can use | mostly |
| 10 | Droplets of a dysprosium gas; the number of atoms | found | **move** | the atoms there are, one droplet's | yes |
| 11 | Twists along a magnetic crystal; the field up and down | found | **move**, up and down differing | the crystal's length, one twist's | yes |
| 12 | Unit cells in one period of a copper oxide; doping | handed | **stay** | | mostly |

Three things to be held to, said now so that they cannot be found afterwards:

- **1 and 2 are found and yet said to stay**, because what was changed is not one of the two amounts. That is a way out
  the rule leaves open, and it will be scored as one: if they stay, the rule was right only with the two amounts named,
  and a rule sorting by "did it move" would have called them handed.
- **12 is sorted by memory and not by the rule.** The rule by itself does not say whether the four is in the law, or
  whether the period is the carriers' wavelength over a cell, which would move with the doping.
- **4 may be neither.** Which whole number one ring gets is chance, and only its spread goes with the rate.

H1 is scored on stay or move, H2 on 3, 4, 5, 7, 9, 10 and 11, H3 on all twelve.

## What was found, 24 December 2026

The sort was committed (ccb8639), then the control answered, then the answers were opened (`runs/hof/key.md`, as the
agent wrote it). Claude opened four of the sources again, for 3, 4, 5 and 11, and searched them; they say what the key
says. The rest is on the agent's word, and it saw 2 and 9 only as search results and 8 mostly in an encyclopedia.

| | The count | What it did | The sort | The control |
| --- | --- | --- | --- | --- |
| 1 | 6 | stayed | right | right |
| 2 | 6 | stayed | right | right |
| 3 | 2 to 13 | moved, with the drop's size | right | right |
| 4 | 0, 1 or 2, either way round | by chance; the average moved with the cooling | right, of the average | right, of the average |
| 5 | about 16 down to 6 | moved, as one over the speed, in steps | right | right |
| 6 | 13 | stayed | right | right |
| 7 | 1 and up | moved, up and down differing | right | right |
| 8 | 5 | stayed | right | right |
| 9 | 1 to about 40 | moved, once past a stress | right | right |
| 10 | 2 to 10 | moved, one for each 1,750 atoms | right | right |
| 11 | about 60 to 0 | moved, up and down differing | right | right |
| 12 | 4 | stayed, over a threefold doping | right | right |

- **H1 held, and tells little.** Twelve of twelve on stay or move, eleven if 4 is given a kind of its own. But the
control, never told of the rule, got the same twelve. As said beforehand: the rule describes, and does not help to
foretell. The likely reason is that both sorters had read the physics.

- **H2 held.** Six of seven. For the balloon the source names the stress and a crack that can run no faster, not the
energy stored over what a crack uses.

- **H3 was killed.** The phase round one ring of gas is a whole number because the ring closes. But which one is
chance: the same cooling gives 0 one time and 1 the next, one way round or the other. The amounts set only how large
they run. So a count can be handed, found, or drawn. Once drawn it lasts about as long as the gas.

## What the rule should not be made to say

- **Staying does not show a K is handed.** Saturn's six and the zinc ion's six stayed because what was changed was not
one of the two amounts. Anyone sorting by whether the count moved would have called both handed. It has to be sorted
by what the count is, and then the amounts named.

- **Handed may be found one level down.** The six round a zinc ion is the ion's size to a water molecule's, settled
once by what zinc is. Change the ion and it can change. So handed is said of a law at the level looked at.

- **The law can offer several.** A crystal allows only certain whole numbers, and which one is taken may still turn on
an amount. For 12 the source says the four is locked by the crystal and does not follow the carriers. The rule by
itself did not say so; memory did.

- **"Something against it on both sides" was not tested.** The answers show gains and losses for 7 and 11, and say
little of it for the others.

Known physics, read. No evidence for the stage, no new number (R1698).

**Added to R1811** (24 December 2026; Tom: "yes, add the third kind to the ruling"). A count can also be drawn by
chance, the amounts setting only how large it runs. That a K stays does not show it is handed.
