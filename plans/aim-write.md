# Aiming by the write

30 December 2026 (Tom: "yes, try aiming by the write"). Engine work: the cycle's write put to a task, finding the aim of a
pool shot. It shows what the write can do in the engine, and is no evidence about the world. Searching outward and then by
halves is classical (Bentley and Yao 1976 for the search with no end given); no number of ours is claimed.

## The question

The computer players fly shots ahead and keep the best. Their aim is the *guess*, the straight way to the ghost ball, or the
mirror's for a bank, and at most a few set steps to either side of it. Can the first page's write find the aim instead, in
how many flights, and is the aim it finds one that a hand with an error can bring off?

## The write, as an aim

- *What is read.* The aims are ways round the white, each a pair. Home is an aim. The thing is the aim that sends the ball
  to the middle of the pocket's mouth: it holds still.
- *What a flight tells.* A shot flown at an edge tells which side of that edge the thing is on, by the side of the pocket
  the ball goes to. No more is used. So a flight costs one edge, and a read of many places is paid for edge by edge.
- *The first read.* Home at the guess, places as wide as a step put in (a slope of 1/64). The side of home is asked, then the
  edges 1, 2, 4, 8 … steps out on that side, until the side changes. The place between the last two is kept.
- *The next reads.* Home goes to the middle of the place kept. The next places are no wider than that step, so for a thing
  that holds still one edge is left to ask, home itself: one flight a read.
- Every turn is a composition of slopes and every middle a half slope, s/(1 + √(1 + s²)). No angle.

## The arms

*Guess*: no search. *Fan*: the page's own, 0.18° at a time to either side in turn, the first aim that pots. *Write*: as
above, giving home. *Chord*: the same bracket, but the next aim taken from how much the two ends missed by, an amount (false
position with Illinois's halving, classical). Each is given 1, 3, 5, 8, 12 and 16 flights.

## The shots

Made by a seeded draw: 300 each of *cuts* (a ball straight to a pocket), *banks* (off one cushion) and *combinations* (a ball
onto a second and that to a pocket), on an empty table and again with five balls more in the way. A shot is kept if some aim
within a slope of 0.12 of the guess pots it, by a scan 0.001 apart. Power 18, struck at the middle. Scored: does the aim pot;
and how often does it with the hand's error of levels 3, 4 and 5 (0.8°, 0.4°, 0.15°), from the scan.

## Predictions, written before the script is run

1. Cuts, empty table: the guess pots more than 80 in 100; the write in 8 flights more than 95.
2. Banks, empty table: the guess pots under 50 in 100; the write in 8 flights more than 85, the fan in 8 under 70.
3. The chord is ahead of the write or level at 5 flights in all three kinds on the empty table, and the two are within 2 in
   100 at 12.
4. With five balls more the write falls behind the fan at 16 flights in at least one kind, since a ball in the way makes the side jump.
5. With the hand's error of level 4 the write at 8 flights beats the fan's aim at any count, by 5 in 100 or more for banks,
   since it ends in the middle of the aims that pot and the fan at their edge.

*It fails at the task* if at 16 flights on the empty table it pots fewer than the fan in two kinds of the three.

## Seen in a trial, before the full run

Some 50 shots a run were flown first to see that the script was right, and they are not in the full run, which has draws of its own.
Three things were changed for it.

- For a bank the side was told by the ball's way just after the cushion, which curves. It is told where the ball passes nearest the pocket.
- The counts are 200 cuts, 48 banks and 200 combinations on each table, banks being slow to find, and the scan that keeps a shot goes by 0.002.
- The write closes in on its mark, and the mark does not always pot: the jaws turn the ball away, it falls short, or the
  white goes in too. So an arm is added, *write, then fan*: the write for up to 5 flights, stopping if home pots, then the
  fan about its home. Its prediction (6): at 16 flights it is level with the fan or ahead in all six. The five predictions above stand as written.

## What came out (`runs/aim-write/out.txt`)

Pots in 100, by flights. "Fan" is the page's way; "both" is the write, then the fan about its home. The write has 5 at most there.

| Shots | Guess | Fan at 3, 8, 16 | Write at 3, 8, 16 | Chord at 3, 8, 16 | Both at 3, 8, 16 |
| --- | --- | --- | --- | --- | --- |
| Cuts, empty table | 88 | 93, 97, 98 | 88, 87, 87 | 87, 87, 87 | 98, 99, 99 |
| Banks, empty | 8 | 13, 29, 35 | 33, 35, 35 | 33, 35, 35 | 33, 38, 42 |
| Combinations, empty | 74 | 82, 87, 88 | 78, 80, 80 | 81, 80, 80 | 85, 89, 92 |
| Cuts, five balls more | 92 | 96, 99, 99 | 93, 94, 94 | 94, 94, 94 | 97, 97, 100 |
| Banks, five more | 21 | 29, 44, 50 | 38, 50, 50 | 42, 50, 50 | 42, 60, 67 |
| Combinations, five more | 72 | 79, 84, 89 | 72, 75, 75 | 75, 75, 75 | 82, 86, 90 |

**By the rule set beforehand the write alone fails at the task**: at 16 flights on the empty table it pots fewer than the
fan in cuts and in combinations, and as many in banks.

1. *Missed.* The guess pots 88 cuts in 100, as said; the write 87, not 95.
2. *Missed.* The guess pots 8 banks in 100 and the fan 29 at 8 flights, as said; the write 35, not 85.
3. *Held.* The chord is level with the write or ahead at 5 flights, and within 2 of it at 12.
4. *Held as worded, not for its reason.* With five balls more the write is behind the fan in cuts and combinations; so it is with none.
5. *Missed.* With the hand's error of level 4 the write's banks are 20 in 100 against the fan's best of 17, 3 ahead and not
   5, and its cuts are 74 against 76. With five balls more its banks are 37 against 24.
6. *Held* (written after the trial, before the run). Both together are level with the fan or ahead in all six at 16 flights.

**Why.** The write does what it is for: in the trial it came to its mark within a few parts in 100,000. But the mark is where
the ball's way passes the middle of the pocket's mouth, and what is wanted is a pot. The two part where a jaw turns the ball
away, where the ball falls short, and where the white goes in as well. The write tells where a thing is; what is wanted has to
be that thing. Where the guess is far off, as for a bank, the write is worth most: 3 flights do what the fan needs 12 for.
Where it is near, looking about it is better. Put together, 3 flights do for cuts what the fan does in 12 to 16.

*Limits.* There are 48 banks a table, so a figure there is good to about 7 in 100 either way; one power and no spin; a shot was kept
only where some aim near the guess pots it, which favours the guess and the fan. The chord uses how much was missed by,
the write only which side, and here the amount saves a flight or two at most. Nothing in it says the write is new or better as a search.
