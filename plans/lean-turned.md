# A lean, when the next read is along another line

*Claude, 27 December 2026. Tom, asked whether to work out what a leaning answer does when the line turns: "yes, work
out the lean". Kind: exact for the main part, the rest a computation on streams made for it. No data and no new number
of the series' own (R1698). `runs/lean-turned/check.py`, about half a minute. It joins `plans/leaning-clause.md`, a
lean on one line, and `plans/turned-line.md`, a sharp answer on lines that turn.*

## The question

A sharp answer holds on any line by places as wide as home's last step (R1910). On one line an answer that leans can
make home run away, where the lean goes with the places (§5, "A lean and the next places"). On any lines there is less
room to begin with, 1.15 of a step and not 2. Is there any left for a lean?

**What would have gone against it.** A lean, however small, by which home runs away on some lines with places as wide
as the step.

## The one condition

e is the way from home to the thing, s home's last step, w a place's width, at most F of s. Steps are small beside the
ring. *What a read leaves* is how far home then is from the thing along that read's line. Take its mean square at the
worst place the thing can be in.

1. **Faults alike to either side** (exact). Home cannot run away on any lines if what a read leaves is, by the mean
   square, under a third of the square of the last step. *Why:* take V = |e|² + ½ s². Its change, on the mean and in
   squares of a place, is at most 3/2 (¼ + q²) − 1/(2F²), q being the root mean square of the fault in places; the two
   worst cases, the thing straight across from home and the thing just past the first place, ask the same. How the
   line lies does not come in.
2. **Any lean at all** (exact): under a quarter of that square is enough, on any lines. The change is then at most
   twice what the read leaves less ½ s².
3. A sharp answer by places as wide as the step leaves a quarter at the worst. So there is room between a quarter and
   a third, and no more. It is also where R1910's 2/√3 comes from: places that wide leave just a third.

## What it gives

| Places, in home's last steps | the place next door kept with the chance p: any lines, exact | one line | quarter turns | by chance |
| --- | --- | --- | --- | --- |
| 1 | under 1/12 | 0.50 | 0.42 | 0.44 |
| ¾ | under 0.34 | 0.85 | 0.81 | 0.81 |
| ½ | every p | every p | every p | every p |

The last three columns are where a still thing's mean square step stops shrinking (computed). The 1/12 is sharp for
lines picked against it: V falls by 0.3 in a hundred a read at 0.08 and grows by 0.7 at 0.09.

- **By places half the step** home cannot run away for any chance of next door, on any lines, the same line too, where
  the argument had reached only ¾. Its steps are within √26 of the moves, about 5, for moves not told by the ones
  before.
- **The right place kept most often** means p under ⅔. Places of 0.6 of a step are then narrow enough on any lines.
- **A lean with a width of its own**, ε by the root mean square, cannot make home run away on any lines by places as
  wide as the step. *Why:* a fault of ε changes R1910's count by at most 2tε, so home's steps are at most 16 ε and √8
  times the moves together (exact, by hand).

## The loss

The width's part of it, w²/12 a read, is the least that a read misses. With a lean of p = 0.05 it is 0.116 of the
whole move by quarter turns and by lines drawn by chance, and on one line the same part of the move along it. At p =
0.2 it is 0.20 and 0.19. By places half the step it is 0.022 to 0.024, near a sharp answer's. With a lean of its own
width, three times the move, it is about 1.9 by the whole step and 0.41 by the half: more than the move, since the
lean sets the step. What a leaning read misses beyond that least is not in these: it is in `plans/lean-loss.md`,
worked out later the same day.

## What it says

The write holds on any line with a lean too, but by places as wide as the step only just: the place next door may be
kept in one read of twelve and no more, where nothing is known of the lines. Turned a quarter each time it is two
reads in five. Places half as wide as the step take any lean of this kind. So a lean is a reason for narrower places,
more so where the line turns, and still picks no width.

## Limits

- Flat near home; the ring's own bounds are not used.
- 1. asks that the faults be alike to either side and the same at every place, and that no move be told by the ones
  before.
- A lean that reaches anywhere on the ring is mended by no width, as before.
- The count V is ordinary, and the condition was not searched for.
- Which lean a thing has, and what turns its line, are the thing's.

## Ruled, 27 December 2026 (R1912; Tom: "yes, add it and record the ruling")

*Whatever line the next read is along, home cannot run away, by moves not told by the ones before, while what a read
leaves is under a third of the last step's square, for a lean alike to either side. What a read leaves is how far home
then is from the thing along that line, by the mean of its squares, at the worst place the thing can be in. A sharp
answer by places as wide as the step leaves a quarter, so a lean has only what lies between. The place next door may
be kept in one read of twelve where the lines may lie anyhow, about two in five by quarter turns, and with any chance
by places half as wide as the step.*
