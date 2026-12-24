# Reads and Writes: the state, for a session iterating on it

*Kept by hand, by the session that changes the paper, in the same pull request. It says where the paper stands, what
it rests on and what is left, so that a session can begin from here and not from a read of all 4,600 lines. Where it
and the paper differ, the paper stands and this page is out of date: put it right. Begun 23 December 2026 (Tom: "this
paper is for ai iteration. arrange so it's useful for that purpose.").*

## How to begin a session on the paper

1. `CLAUDE.md` is already loaded: its standing rules are the wording the paper must keep, newest first in each group.
2. Read this page. To evaluate the paper rather than change it, read `papers/reads-and-writes-claims.md` next: the
   claims by kind and check, the four questions an evaluation asks, and the paper's terms in standard words.
3. Read `papers/reads-and-writes-map.md` for the section and paragraph that the work touches, and read those lines of
   the paper by offset, never the whole paper. The map gives every place a ruling is used.
4. For a ruling's own words, search SPN (`papers/serial-parallel-nowhere.md`) for `**R1234**`.
5. Before and after changing anything a check stands behind, run `runs/rw-map/checks.sh` (about two minutes).

## Recording a ruling in the paper

Each ruling Tom approves ("Add and record", "yes") goes into every one of these in one pull request, then the pull
request is merged without asking (CLAUDE.md):

1. **The paper**: the passage, tagged (R1234), in the section the map shows for its topic; new references in the
   main list, alphabetical, marked "(Not opened.)" or "(Abstract only.)" unless opened.
2. **`CLAUDE.md`**: one line at the top of its group of standing rules, with Tom's words, what was checked, what to
   say and never say, and the rulings it refines.
3. **SPN**: the ruling's entry after the last one, and a "R1234 recorded" bullet after the last such bullet.
4. **`papers/reads-and-writes-changes.md`**: a dated italic line at the end.
5. **`docs/files.md`**: an entry for each new file, before the newest entry.
6. **The plan** in `plans/` the work came from: a section for the ruling.
7. **This page**, where the ruling moves a premise, a limit or an open item; then
   `python3 -I runs/rw-map/build.py` to regenerate the map.
8. **The claims page** (`papers/reads-and-writes-claims.md`): a row for each claim the ruling adds or changes, with
   its kind, check, search and place; `build.py --check` then checks the row.
9. **Checks**: a new check's script in `runs/<topic>/` with its output beside it as `.txt`, reproduced by
   `python3 -I script | diff - script.txt`.

Before taking a number, check it is free: `grep -c '\*\*R1234\*\*' papers/serial-parallel-nowhere.md`.

## Where the paper stands

- **What it claims.** Reproduction: known results reached by the read's route, and assemblies of classical pieces read
  in the series' terms. It has no number of its own and predicts nothing the classical account does not (R1698,
  confirmed by R1802). One physical prediction is registered, Ω_m = 1/π, its derivation not accepted (Closing).
- **What it is.** Part I (§1 to §6a) is relation space and the core ideas (R1683); Part II is geometry, a and b
  completed; Part III is a and b in other stuff, with the runs on measured data. The world-of-cycles hypothesis is a
  separate one (R1745), stated in §15.
- **Its claims and their searches** are on one page, `plans/assembly-claims.md`. Add a new "not found" there when it is
  recorded, with its search, in the paper's own words for depth.
- **Its reader** is an AI model that evaluates it or iterates on it (23 Dec 2026, Tom: "ai is the audience so they can
  evaluate and iterate on it."). The paper's "For the reader" says so at the top, and the claims page serves the
  evaluator. Every part's claims are on it: Part I's 105 rows, Parts II and III's and the Closing's 126.
- **Its last stock-take** is `plans/stock-take-4-dec-2026.md` (23 Dec 2026).

## What is put in

Named wherever a chain is stated; never "from nothing" (R1716).

| Premise | Ruling | Where |
| --- | --- | --- |
| A finite capacity, K places, no size and no N; K a whole number of 2 or more | R1702, R1703, R1796, R1803 | §3, §4 |
| The linear rule: comes out for three members from two conditions; for a pair rests on the pair being the same with or without a third | R1741, R1742 | §2 |
| No facing is preferred, which sets the thumb at 1, partly true by definition | R1739, R1761 | §2 |
| The weight, the even turn's; follows from the linear rule, the join and a peak, and is still a premise as far as data go | R1686, R1695, R1751 | §2, §3 |
| A record keeps its order; the laws are the same at all times and places | R1786, R1788 | §6, Part II §11 |
| For the dual vantage, that the 1 is a length (B = A) | R1766 | §6 |
| For J in an aggregate, that parts are composed as lumped values with independent errors | R1804 | §4 |
| For the arithmetic, a row of discrete things, same or different, and a mark | R1716 | §5 |

What is no longer put in: that what is read is a relation space (the single vantage has one, R1719).

## Limits recorded

Each was looked for and is kept as a limit, not closed.

- No record tells the whole's place, turn, size or handedness, seven numbers and a bit (R1784); the dual vantage
  declares only the length (R1786).
- A record tells time's order and nothing of its spacing (R1788).
- A read's orientation is no fact by itself, only same or opposite against another (R1771).
- What sets which place lies across is in neither the relation space nor the record (R1783).
- The primes: 3 on the line, the half points at eight, which K a read uses, a read telling a three-party turn apart,
  the laws that do not commute (R1800).
- K's routes check consistency and give no number (R1802); a K named before its data predicts only by two routes physics
  does not already tie (R1805); any K works and nothing in a relation is a size (R1803).
- No read notices its own J; J is noticed only against a finer read (R1804).
- No read holds how many facings there are or how they are packaged: a record tells the count after at least n reads,
  only as finely as J allows, K growing as √n to tell it (R1808), and no record tells the packaging, which is in its
  key (R1807).
- If a thing is written in levels, a cycle finds the K its writes need from its own count, K flowing up as a bound and
  the criterion down, only the whole's put in, and taken as the whole's own J no number is chosen, the parts' K then
  growing as the cube of the whole's; one count cannot set both the whole's K and its middles' criterion, and each level
  taking the J of the level above determines the nest; whether things are written in levels is held (R1809).

## Left for Tom

Seams and choices a session must not settle by itself. Remove an item when Tom rules on it.

Marked "not ruled" in the paper:
1. §3, "A look and the turn": the pages put the whole relation space in two looks where §3 puts it in one read of K
   slots; which is the read's is Tom's to say.
2. §6, "One look, and once round": whether the dual vantage is the full turn and its record, or the declared circle
   the record approaches.
3. §1, "Laid straight": the chord through the pivot as the place the read is taken from, the working note's reading.

Smaller:
4. Sheppard's correction, cited for the variance only: its year, 1897 or 1898, is to be checked (R1804).
5. The Closing's open questions still say "corner" in one item ("Is the thing read put on the corner?").

Held, not ruled:
6. R1809's premise, held: that every level of a thing is read and written. The mechanism, if a thing is written in
   levels, was ruled on 24 Dec 2026 (§4 "If a thing is written in levels"); the premise waits on something outside the
   series' own model, a thing measured at nested levels whose ratio of K between levels follows √m
   (`plans/written-levels.md`, `nested-levels.html`).
7. Whether to rewrite the prose itself in a terser form for an AI reader is Tom's; the change that addressed the paper
    to an AI reader kept the prose, and the claims page now covers every part.
8. R1810's expectation, held: that the K at which a thing holds differs widely between physical systems, and that the
   point may be a band that depends on the past. What makes a K found or handed is ruled (R1811). That point and band
   are one thing, told by the wait against how many failures must come together, is ruled (R1812; §4, C4.21;
   `plans/pob-plan.md`). Tried on superconducting rings, whose count is times round and not a K (C4.22;
   `plans/scr-plan.md`) the wait closes the band in large thin ones, and in small ones the ends come within one count,
   which R1812 now says too. Not shown: that the turning cylinders' rolls are kept so. Tried blind on twelve counts,
   handed and found mixed (`plans/hof-plan.md`): all as sorted, and a sorter without the rule did as well. A third
   kind, a count drawn by chance, is now in R1811, on one case. Open: whether the three are all there are. Tried on
   the turning ring of fluid, a K (C4.23; `plans/rof-plan.md`), a quiet ring's band does not wear with the wait, as
   the law has it. Some quiet rings go back and forth between two counts. On parts made by us (C4.24;
   `plans/pbc-plan.md`) a band with no whole count between its close ends does so and never rests, which R1812 now
   says too. Open: which the fluid's rings are; no published timing found is long enough to tell, and the words found
   ("irregular", "non-periodic") lean against a clock (`plans/baf-plan.md`).

From the Parts II and III read-through (23 Dec 2026):
9. §8, "A is a zoom", says "the thumb places the read", where R1757 has the read counted in the thumb and never
    standing about it, and the orientation giving where.
10. §16, "What counts", quotes Tom's "The stretch goal is new results, and that now seems more and more likely", which
    stands against R1698 and R1802; whether to keep it as dated history or say so beside it.
11. Two "not found" give no depth ("The π-free core, exact" in §16, the Closing's "Searched for").
12. R1233 is cited in §12 ("Find the z") and by `plans/gmf-plan.md`, but SPN has no entry for it.
13. §9's worked example rests on `runs/two/two_thumbs.py`, which has no saved output, so `checks.sh` does not cover it.

## Open questions

The paper's own list is the Closing's "Open questions" (the map gives its line); the first are of relation space,
the read and the write, and the later ones were left by the runs. The handles for a number of the series' own are two
(R1698): tie the tick to something the hypothesis names, or name a thing's K before its data.
