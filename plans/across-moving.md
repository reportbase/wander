# Is the rule for the place across told for a thing that moves?

*Plan, 27 December 2026 (Tom: "Plan the moving case"). Made-up places and moves, never evidence about the world. Script:
`runs/across-moving/check.py`, seed 34. Written and merged before it is run; the script was tried on one path with its
output not looked at.*

**The question.** For a thing that holds still, read by the first page's write in space, one record told most of the
rule for the place across and two vantages told all of it (`plans/across-told.md`). That rested on the thing holding
still, which makes each kept place lie inside the last. It was argued that a thing that moves, with no most it can move
put in, leaves one record open to every rule, and asked whether two vantages still tell it, as they told which acts go
together (R1905).

**The set-up.** That of `runs/across-told/check.py`: its two vantages, their places and facings given; its write, with K
free; its five rules, both records written with a quarter roll every act. The thing starts about ten thumbs off and
moves by a bell of 0.02 thumbs each way an act, as in `plans/key-moving.md`; 40 paths, 50 acts to settle and 100 kept.
The two vantages read at the same acts, which is given. With nothing of the move put in, a moving thing can be anywhere
at each act, so the kept places of different acts say nothing together: an act is caught by one record where its kept
place, read with the rule, holds no point a thumb in front, and by two where the two vantages' kept places at that act
share none.

- **The right rule is never caught** (exact: the thing is in both kept places).
- **One record by itself never catches any rule** (argued). A kept place read with any rule is a wedge about the line
  toward its own middle, which is where that reading puts home next; home stays in front, since its steps settle at
  about the move, so that line holds points a thumb in front.
- **Two vantages catch each wrong rule at 0.02 to 0.6 of acts** (a wide choice), **and on at least 0.95 of paths** (a
  choice). The reasoning, rough: a kept place is narrow one way only, so it is near a half-plane from its vantage,
  bounded by the line through the vantage square to the read. Under a wrong rule the second vantage's half-plane is
  turned about its home by however far the rolls have drifted, which is any amount. Two half-planes meet, if at all,
  along the line where their planes cross, each on one side of where its edge crosses it; with the two turned anyhow
  that misses something like a quarter of the time, less where both point forward to near the same place, as these do. A
  hundred acts at even a fiftieth each would catch nearly every path.

**Kills.** Any right reading caught; any act caught by one record alone; a wrong rule caught at under 0.02 or over 0.6
of acts, or on fewer than 0.95 of paths.

**What it would come to.** If these hold, for a thing that moves, with K free and nothing of the move put in, one record
leaves the rule for the place across open, as R1783 has it, and two vantages with places and facings given tell it, act
by act, as they told which acts go together. Then whether one record tells it hangs on what is put in of the thing:
holding still, yes for the most part; moving, no. No R number is taken; a wording on the two plans goes to Tom after the
run.

**Not taken up.** A most the thing can move, or two shares (R1909, R1913), with K held or put in by the reader, which
would bind acts together again. Vantages whose places or facings are not given, and which acts go together, here given.
The handover in place of the first page's write.

## Results (27 December 2026; Tom: "Run the check")

Output `runs/across-moving/check.txt`, a minute. `runs/across-moving/why.py`, written after the run and marked so, finds
where each reading puts home and how the catches fall across paths (`why.txt`; its roll from outside is drawn afresh, so
that row is not the same draw as `check.py`'s).

| the second record read with | acts caught by the record alone | acts caught with both | paths with an act caught |
| --- | --- | --- | --- |
| a quarter roll every act (right) | 0 | 0 | 0 |
| an eighth roll every act | 0 | 0.140 | 0.425 |
| one radian every act | 0 | 0.041 | 0.675 |
| never rolled | 0.900 | 0.900 | 0.900 |
| rolled from outside, drawn afresh | 0 | 0.062 | 0.675 |

- **Held:** the right rule was never caught. Three wrong rules (an eighth roll, one radian, a roll from outside) were
  never caught by one record alone, and with both vantages were caught at 0.04 to 0.14 of acts, inside 0.02 to 0.6.
- **Killed: paths caught.** Those three were caught on only 0.43 to 0.68 of paths in a hundred acts, not at least 0.95.
  The catches fall on some paths and not others: an eighth roll was never caught on 0.575 of paths and caught at a tenth
  of acts or more on 0.300. The plan took the acts as if each were drawn afresh; they are not.
- **Killed: never rolled.** It was caught by one record alone, at 0.90 of acts, and so with both at 0.90, over the band.
  Read never rolled, the record put home behind the vantage on 0.90 of paths by the last act, and a place about a home
  behind holds nothing in front. The plan's reason that home stays in front was wrong as said: the wrong readings put
  home far off, by the last act at a median cosine of 0.25 with the way the vantage faces for an eighth roll, 0.57 for
  one radian and 0.78 for a roll from outside, against 0.99 for the right one. They stayed in front, and so held a
  point; that is all the in-front test asks. The kept places leant +0.026 of a place to one side, so the drift is not a
  lean.

**So.** For a thing that moves, with nothing of the move put in and one read a vantage an act, the rule for the place
across is not told reliably by one record or by two vantages: a wrong rule that keeps home in front went uncaught by
both on a third to more than half of the paths in a hundred acts. So there it is kept with the record, as R1783 and
R1903 have it. One record catches a reading that puts home behind the vantage, and that is all. For a thing that holds
still the same two vantages caught every wrong rule (`plans/across-told.md`). Which acts go together, by contrast, was
told by two vantages in space on every path (R1905); there each vantage read the thing on two of a pair's rings an act,
so its place was narrow both ways, where here it is narrow one way. No R number is taken. Made-up places and moves,
never evidence about the world.
