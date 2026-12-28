# Does a still second thing tell a moving thing's rule for the place across?

*Plan, 28 December 2026 (Tom, asked whether to write the plan for a still second thing telling a moving thing's rule for
the place across: "yes"). Made-up places and moves, never evidence about the world. Script: `runs/across-pair/check.py`,
seed 35. Written and merged before it is run; the script was tried at a tiny size with its output not looked at.*

**The question.** For a thing that moves, no record tells the rule for the place across, and two vantages do not tell it
reliably either, so it is kept with the record (R1919, R1922; `plans/across-moving.md`). For a thing that holds still,
one record tells most of it, since read under a wrong rule its kept places stop nesting (`plans/across-told.md`). One
cycle can read two things (R1925). If it turns its next read by one rule for both, a still second thing's record tells
that rule, and so tells it for the moving thing as well. How still does the second thing have to be?

**The set-up.** One vantage, at the origin facing along the first axis, as the first of `runs/across-told/check.py`'s,
whose `step` and `cell` are used as they are. It reads two things by the first page's write in space: home a direction,
each read along the line from home toward the place across, K places from home to it, home to the middle of the place
kept, the next K the first count whose places are no wider than that step (R1898). S starts about ten thumbs off, as
`across-told`'s things do, and holds still or drifts by a bell of σ thumbs each way an act, σ = 0, 10⁻⁴, 10⁻³ or 10⁻². M
moves as in `runs/across-moving/check.py`, by a bell of 0.02 thumbs an act. Each keeps its own record, home and K. **One
rule rolls the place across for both at every act; that it is one rule is put in.** Records are written with a quarter
roll every act and read with it and with the four wrong rules of `across-told`, a roll drawn from outside being drawn
once for the pair. 400 pairs, S's record over 12 acts, as there.

A rule is caught for the pair where S's record, read with it over its 12 acts, leaves no direction a thumb in front (the
whole cell, as `across-told` tests one record). Since the rule is one for both, a catch on S is a catch for M: that is
by construction, and is what is put in. M's own record, read act by act as `across-moving` reads it, is run apart as the
control; where it catches a rule the pair would too.

## Predictions

**S holding still (σ = 0).** The pair is caught as S is, so these are `across-told`'s one-record numbers again, on new
draws:

- **The right rule is never caught** (exact: S is in every place it kept).
- **An eighth roll and never rolled are caught for at least 0.98 of pairs.** In `across-told` both were caught for every
  thing, by act 7 and act 5. The band is a choice.
- **One radian: 0.70 to 0.90; a roll from outside: 0.85 to 0.97.** `across-told` found 0.80 and 0.93 (0.91 in `why.py`,
  drawn afresh); a binomial spread on 400 is about 0.02, and the bands are wider by choice.

**S drifting.** For a still thing a read brings about a bit, so its places halve at each act: at act n they are about
π/2ⁿ⁺¹ of a radian wide, 10π/2ⁿ⁺¹ thumbs across at ten thumbs off, 0.0077 at act 11 and 0.0038 at act 12. The places are
narrow one way only. Drift between act n and act 12, about σ√(12 − n) that way, breaks the nesting where it is more than
the place at act n is wide, and then the right rule is caught as well.

- **σ = 10⁻⁴: the right rule is caught for under 0.05 of pairs,** and the wrong ones as at σ = 0, within the same bands.
  The drift by act 12 is about 3·10⁻⁴, ten times under the last place's width.
- **σ = 10⁻²: the right rule is caught for over 0.5 of pairs.** A single act's drift is more than the places of acts 11
  and 12 are wide. The rule is then not told: a catch says only that S moved.
- **σ = 10⁻³: reported, not foretold.** The drift by act 12 is about the last place's width, so it can go either way.

**M alone (the control).** M's own record, read with each rule, act by act, 40 paths, 50 acts to settle and 100 kept,
as `across-moving`:

- **The right rule is never caught; an eighth roll, one radian and a roll from outside are caught at under 0.01 of
  acts.** `across-moving` caught them at none, from its second vantage. Never rolled is reported; it was caught at 0.90
  there, by home put behind the vantage.

**Kills.** The right rule caught at σ = 0. A wrong rule outside its band at σ = 0 or σ = 10⁻⁴. The right rule caught for
0.05 or more of pairs at σ = 10⁻⁴, or for 0.5 or fewer at σ = 10⁻². In the control, the right rule caught, or one of the
three wrong rules caught at 0.01 of acts or more.

**What it would show, if it holds.** Within the framing, where one cycle reads two things and turns its next read by one
rule for both, a second thing that holds still tells that rule, and so tells it for a thing that moves, whose own record
does not. The second thing has to be still to within about the width of its last place over the acts read, or the rule
is not told and the catch says only that it moved. **What it would not show:** what in the world the still thing is,
that anything reads two things, or that a cycle's rule is one for all it reads. Those are put in. With a rule for each
thing, S tells nothing of M's, by construction. Worked with S's record over 12 acts, past which its places get too fine
for the check's arithmetic.

**Run:** `python3 -I runs/across-pair/check.py`, about a minute; output in `runs/across-pair/check.txt`.

## Results (28 December 2026, Tom: "Run the check")

Run as merged, about 35 seconds; output in `runs/across-pair/check.txt`. `runs/across-pair/why.py`, written after the
run and marked so, finds why two predictions failed (`why.txt`). Share of pairs caught, S's record over 12 acts, one
rule for both:

| S drifts an act | right rule | an eighth roll | one radian | never rolled | rolled from outside |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.0000 | 1.0000 | 0.9900 | 1.0000 | 0.9500 |
| 10⁻⁴ | 0.0000 | 1.0000 | 0.9900 | 1.0000 | 0.9550 |
| 10⁻³ | 0.0000 | 1.0000 | 0.9875 | 1.0000 | 0.9575 |
| 10⁻² | 0.0250 | 1.0000 | 0.9850 | 1.0000 | 0.9525 |

- **Held:** the right rule was never caught with S still, nor at 10⁻⁴ or 10⁻³ an act. An eighth roll and never rolled
  were caught for every pair; a roll from outside for 0.95 to 0.96, inside 0.85 to 0.97. In the control M's own record
  caught none of an eighth roll, one radian and a roll from outside at any act, and never rolled at 0.45 of acts
  (reported; 0.90 in `across-moving`, read from the other vantage).

- **Killed: one radian.** It was caught for 0.99 of pairs, over 0.70 to 0.90. The band was taken from `across-told`'s
  one-record figure, 0.80, which was read from its second vantage; this run reads from the first. Read from each, on the
  same things, one radian is caught for 0.99 and 0.83 (`why.py`). It is caught more often, not less, so a still second
  thing tells the rule better here than foretold.

- **Killed: S drifting 10⁻² an act.** The right rule was caught for 0.025 of pairs, not over half. The plan took S's
  places to halve at every act, to 0.0038 thumbs across by act 12. They do not: K at the first count whose places are no
  wider than home's step goes up by less than a doubling an act, and by act 12 the places are about 0.046 thumbs across
  (median; the least 0.015), twelve times what the plan took, and the same at every drift tried (`why.py`). A drift of
  10⁻² an act, about 0.03 by act 12, is under that, so S's places still nest and the rule is still told. How far S may
  drift before a catch says only that it moved was not found in the range tried.

**So.** Within the framing, where one cycle reads two things and turns its next read by one rule for both, a second
thing that holds still, or drifts by up to a hundredth of a thumb an act at ten thumbs off, told that rule over 12 acts:
every wrong rule was caught for 0.95 to 1 of pairs and the right one for at most 0.025. The moving thing's own record
caught none of the three wrong rules that keep home in front. What is put in: that one rule turns the place across for
both, and that one cycle reads two things (R1925). What in the world the still thing is is not said. Made-up places and
moves, never evidence about the world. No R number is taken; a wording goes to Tom.
