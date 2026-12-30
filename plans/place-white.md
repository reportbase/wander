# Placing the white by the share

30 December 2026 (Tom: "yes, try placing the white by the share"). Engine work: the share of a contact, a along the line of
centres and b across it, a + b = 1, turned round to say where the white will stop. It is no evidence about the world, and the
mechanics used is classical (the plain cut, the slide and the roll in closed form; players know it as position play).

## The question

A pot fixes the cut, so it fixes the share. What is left to choose is the power and how high the white is struck. Told where
the white is wanted, can the share say which power and height to try first, and is that better than looking about?

## What the share gives, before any flight

The white comes to the ball with a speed and a roll. The energy it keeps is the part b, along the line across the centres,
with the little the loss leaves it along them; its roll it keeps whole. From there the cloth is in closed form: it slides
till the roll and the going agree, two sevenths of the slip gone from its speed, then rolls to a stop as the square of its
speed. The way from the strike to the ball is the same two pieces. At a cushion the going is turned back with a share of it
lost, one number put in. So a power and a height give a place with no flight, and the pair whose place is nearest the
wanted one is the *guess*. The directions are pairs throughout.

## The arms

- *Look*: powers and heights spread evenly over all there are (Halton's points), the nearest kept.
- *Near*: half its flights so, the rest about the best so far, by steps that shrink.
- *Share*: the guess; then, as each flight says by how much it missed, the place aimed at is moved by as much the other way
  and the guess made again. Where that comes no nearer in three flights, the next best guess is taken up.
- *Even*: the same with the share always called even, a = b, to see whether the share is what does it.

Each is given 1, 2, 4, 8 and 16 flights.

## The shots

A seeded draw: the white, a ball and a pocket, the ghost's aim, on an empty table. The wanted place is where the white stops in a
flight with a hidden power (8 to 34) and height (−0.5 to 0.6), kept if the ball goes down and the white does not, so it can always be had.
In three kinds of 200, by the cushions the white met in that flight after the ball: none, one, two or more.
Done if the ball goes down, the white stays up and it stops within two balls' width (4R) of the place; the miss is noted too.

## Predictions, written before the script is run

1. No cushion: the share's first guess is done in more than 60 in 100, and look's first in under 15.
2. No cushion: the share in 4 flights over 90; near in 16 under that.
3. One cushion: the share in 4 flights is ahead of near in 8.
4. Two or more: the first guess is done in under 25, and at 16 flights the share is not ahead of near by more than 10.
5. The share is ahead of even at every count in the first two kinds, by 20 or more at the first flight with no cushion.

*It fails at the task* if at 8 flights it is behind near in two kinds of the three.

## Seen in a trial, before the full run

Thirty places a kind were flown first, with a draw of its own (seed 9001). The predictions above stand as written, though the trial already
goes against the first (look's first flight is done in half of the no-cushion places, two balls' width being wide there).

- The share's first guess is good and its corrections stop helping after about four flights, so an arm is added, *share, then near*:
  the share for up to 4 flights, then steps about its best that shrink, as in *near*. Its prediction (6): at 16 flights it is level with near
  or ahead in all three kinds, and at 4 flights ahead in all three.
- The whole is run again with done meaning within one ball's width (2R). Prediction (7): there the share's lead over near at 4 flights is
  larger than at two widths in the no-cushion kind.

## What came out

The first full run stopped on a fault before it printed anything (for some places the closed form has no guess, and *share, then near* had
nothing to start from; it now starts from the middle there). The run after it is `runs/place-white/out.txt`. Done in 100, 200 places a
kind, within two balls' width and, after the stroke, within one:

| Kind | Arm | 1 flight | 2 | 4 | 8 | 16 |
| --- | --- | --- | --- | --- | --- | --- |
| No cushion | near | 49 / 25 | 58 / 37 | 76 / 49 | 88 / 71 | 94 / 84 |
| | share | 77 / 46 | 87 / 81 | 89 / 84 | 89 / 86 | 89 / 87 |
| | even | 13 / 6 | 21 / 11 | 25 / 13 | 32 / 19 | 38 / 20 |
| | share, then near | 77 / 46 | 87 / 81 | 89 / 84 | 99 / 97 | 99 / 98 |
| One cushion | near | 34 / 21 | 38 / 23 | 60 / 40 | 76 / 55 | 92 / 83 |
| | share | 39 / 15 | 55 / 38 | 62 / 52 | 70 / 60 | 73 / 66 |
| | share, then near | 39 / 15 | 55 / 38 | 63 / 52 | 83 / 71 | 91 / 87 |
| Two or more | near | 6 / 3 | 6 / 3 | 16 / 9 | 32 / 19 | 81 / 65 |
| | share | 16 / 6 | 26 / 13 | 33 / 21 | 35 / 25 | 39 / 27 |
| | share, then near | 16 / 6 | 26 / 13 | 34 / 22 | 55 / 39 | 69 / 62 |

By its own rule it does not fail: at 8 flights the share is behind near in one kind, one cushion.

1. Missed: the first guess is done in 77, as said, but look's first in 49, two balls' width being wide where the white goes no great way.
2. Missed, narrowly in its first half (89 for over 90), and near in 16 is 94.
3. Missed: 62 in 4 flights against near's 76 in 8.
4. Held: 16, and at 16 flights it is far behind near.
5. Held: ahead of even at every count in both, by 64 at the first flight with no cushion.
6. Missed: ahead at 4 flights in all three, and at 16 ahead, level and behind (69 against 81).
7. Held: a lead of 35 at one width against 13 at two.

**What it says.** Where the white meets no cushion, the share places it: within one ball's width in two flights as often as a search
does in sixteen. Called even it does not, so it is the share that does it. A cushion takes most of that away, the
number put in for it standing for a good deal of the cushion's working, and after two or more the guess is only somewhere to begin. The share's own
corrections stop helping after about four flights. The hand's error was not looked at, nor other balls in the way. Nothing in the engine or
the games is changed.

## Tried in nine-ball, in the games repo

30 December 2026 (Tom: "yes, try it in 9-ball"). For each pot the share weighed 171 powers and heights by how good a shot at the
next ball the white would be left, with no flight, and the best six were flown beside the twelve set shots the computer already
flies. With the hand's error the leave was 3 to 5 in 100 better, and six more set shots did 1 to 6. It won no more games: 2,207 to 2,171 against the player as it
is, on racks kept for that count, after 954 to 874 on the first racks. The lead is
half the spread luck gives. (No rule for what would count as a gain was written down before those racks; this note first said one was.) So nothing was put into the games. A dozen flights already find a leave about as good as the hand can use.

## Put to use for the player, in the games repo

30 December 2026 (Tom: "yes", to an aid in trick shots by which you tap where the white is to stop, and "yes" to the same in the
other pool games). There the share helps: one shot is given, its aim fixed, and the power and height are found. On made-up tables
162 of 185 places the white could reach were met within a ball's width, and in six pool games 218 of 240. No prediction was
written beforehand: it is a count of how the aid does, and no test. The account is in the games repo's `docs/tables.md` and in
`papers/pool-engine.md` §11 (Tom: "yes, add it to the paper"). The made-up tables were counted again the same day with a better
generator, 141 of 159, and the hand's error measured: `plans/place-hand.md`.
