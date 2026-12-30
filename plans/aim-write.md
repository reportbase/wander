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
