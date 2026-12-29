# CUP: a cup that a fast ball rolls over, by events

*29 December 2026, Tom: "yes", to bringing pool golf's cup into the engine's events. Engine work. Not a test of the read–write hypothesis, and no
evidence for it.*

A pocket takes a ball at any speed. Pool golf's cup does not (Tom, 12 Dec 2026, in games: "if the ball is going to fast it should no fall in the hole."), and a hook of the
game's (`TRAP`) judged it, so its shots were stepped. The hook asked, as the ball came over the cup, whether it would have fallen its own radius by the far side at the speed it had then (Holmes 1991, in its simplest
form).

The engine can ask it of the fall itself, with nothing foretold. A ball on the cloth whose centre comes over a cup begins to fall. If its centre is still over the cup when it has fallen
`drop` of its radius, √(2·drop·r/G) later, it has dropped. If its centre leaves first, it meets the far rim: its going into the rim is cut to `lip` of what it was, its going along the rim is
kept, and it rolls on. Coming over, falling far enough and leaving are three moments, each a root. At a steady speed the two rules are one.

What is put in: `drop` and `lip`, ratios, the game's (1 and 0.45), and the cup's radius; that the ball goes on along the cloth while it is over the cup; and that a ball off the
cloth goes into a cup as into any hole, as in the game.

## Run 1

`runs/cup/cup.mjs`. Written before the engine's change and the script.

1. A table with no cup plays bit for bit as it did. Killed by one shot of 265.
2. A ball rolled over a cup on a level cloth, at any speed and any line: dropped or not, and how it goes on if not, are what is worked out apart from the engine. Killed by one wrong answer, or at 10⁻⁹ of the speed.
3. The tick made 1, 2, 4 and 8 times as fine comes nearer the events' leaving each time, in the middle.
4. Beside the old hook at a fine tick, dropped or not agrees in 98 putts of 100 at least.
5. Putts on a slope among posts all end: none frozen, none given to the tick, none left lying over the cup.
6. The same putts on a table four times as large are bit for bit the same.

### What came out

`runs/cup/cup.txt`. All six held.

1. 265 shots of 265 bit for bit.
2. 8,000 balls, none wrong, 120 of them within 1 in 100 of the edge between dropping and not. The moment of dropping is within 4·10⁻¹² of the fall. The going on was asked of where the ball is in the frames after, to 1.3·10⁻⁷ R,
   which is as fine as the frames are kept; a first script asked it of where 74 balls stopped, to 2·10⁻¹⁵ of the speed. That script also called 48 balls wrong that had rolled over, come back off a cushion
   and dropped then; the check now asks of the first crossing by its moment.
3. By three seeds, 1.1 to 1.7·10⁻² R at the tick, and 1.5 to 2.1·10⁻³ at one 8 times as fine, about half at each doubling.
4. 890 of 900 (298, 297 and 295 of 300). In 9 of the 10 only the events drop the ball: the cloth slows it over the cup, and the hook judged by the speed it came with.
5. 900 of 900 end: 258 dropped, 279 rolled over and did not drop, none frozen, stepped or left lying over the cup.
6. 900 of 900 bit for bit.

A ball at rest over the cup drops, by events and by the tick. Limits: while it is over the cup a ball goes on as on the cloth, its height untold; two balls over one cup do not know of each other but as they always do.
