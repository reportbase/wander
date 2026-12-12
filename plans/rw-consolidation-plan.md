# Reads and Writes, part 1: consolidating the opening

*12 December 2026. Tom: "make a consolidation plan", after an outside review of `papers/readers-and-writers.md` found
"roughly a quarter of the file now sits ahead of `## Abstract`", with "core claims like `h, v, 1`, `Ω`, and
`stage vs. play` … restated three or four times before `§0` begins". A plan only: nothing in the paper is moved until
Tom answers the four questions at the end.*

## Where it stands

`papers/readers-and-writers.md` is 2,696 lines. The Abstract starts at line 713, so 712 lines (26%) come before it.
They grew one ruling at a time, each placed at the head because it was the newest point:

| Lines | Block | What it is |
| --- | --- | --- |
| 1–11 | title, byline | front matter |
| 12–93 | **The foundation: h, v and 1** (R1617–R1619, R1633) | the paper's own opening argument |
| 94–117 | Reading; How this paper is kept; What is new | front matter |
| 118–165 | The thesis, met in gravity (R1622); The DHV's flaws (R1625); Where the SHV is preferred (R1627) | assessments, each held in full in the physics paper §13 |
| 166–169 | The paper is about the read | front matter |
| 170–322 | thirteen ruling blocks on the sweep: Ω is the sweep (R1524), the heat map (R1540), synchronous (R1541), not walked (R1546), whole maps (R1585), picking a sweep (R1590), Ω's total (R1591), the identities (R1592), calculus (R1593), two rotations (R1595), the index (R1596), gradients (R1597) | the read's geometry, §3's subject |
| 323–378 | V known (R1525); trigonometry (R1577, R1579); neither clean (R1580); what V = H reconciles (R1634); scale (R1635) | the two vantages' declarations |
| 379–424 | **The central premise: one distance** (R1631) | the paper's premise |
| 425–454 | **Start here: the mean and the median** (R1440) | the way in |
| 455–665 | **The central hypothesis: the read–write cycle** (R1320 … R1636), with the aggregation law, the Proposition (when faces cancel), the search, the stage and the spin, what would fail it, TCK | the hypothesis and its gravity |
| 666–712 | **What kind of claim each is** | the key and the claims table |
| 713–772 | **Abstract** | |
| 773– | §0–§5, Where the ideas come from, Code and data, References | the body |

Restated before §0: h, v and 1 (the foundation, the Abstract, "Ω is the sweep", "Trigonometry begins"); Ω and its total
(R1524 and R1591, two paragraphs saying parts of one thing, and the foundation); stage and play (the hypothesis, the
Abstract's "One stage, many plays", the stage and the spin); the thumb (the premise, R1633's paragraphs, §0 step 2).

## The proposed order

1. **Title and byline.**
2. **Abstract**, moved to the top, unchanged in content.
3. **What kind of claim each is**, straight after it: the key a reader needs before any claim.
4. **Front matter, short** (Reading; How this paper is kept; What is new; The paper is about the read), together, about
   40 lines.
5. **The foundation: h, v and 1**, the first section of the body, as the Abstract's first paragraph promises.
6. **The central premise: one distance.**
7. **The two vantages' declarations** (new heading, nothing new written): V known (R1525), trigonometry (R1577, R1579),
   neither clean (R1580), what V = H reconciles (R1634), scale (R1635). They are about the vantages and sit with the
   premise, which names the one declaration they share.
8. **Start here: the mean and the median.**
9. **§0–§5**, receiving the blocks that belong to them:
   - **§3 Up: the read** gains a subsection, *The sweep, its map and its total*: R1524 and R1591 merged into one
     paragraph on Ω (every point of both kept, R1424), then R1540, R1541, R1546, R1585, R1590, R1592, R1593, R1596,
     R1597, in that order (map, timing, what it is not, how maps meet, the pick, the total, the identities, calculus, the
     index, gradients).
   - **§2 The plane** gains R1595 (two rotations), beside the plane's own account of turning.
10. **The central hypothesis: the read–write cycle**, moved whole to after §5, unnumbered so §6–§12 in part 2 keep their
    numbers (R1594). The Abstract and "Start here" point to it. Its gravity subparts (where a pull's lack of face comes
    from, orientation, the aggregation law, the Proposition, the search, the stage and the spin) stay with it.
11. **The thesis in gravity, the DHV's flaws, where the SHV is preferred**: each reduced to a short paragraph pointing to
    the physics paper §13, which holds them in full (R1531). Any sentence not already in §13 is moved there first.
12. Where the ideas come from, Code and data, References, as now.

Before §0 there would be about 250 lines instead of 712, and each of h, v and 1, Ω, the stage and the thumb would be
said once in full, with the Abstract summarising it.

## How it is done, in three passes

1. **Move only.** Paragraphs are moved, none reworded. A script checks that every paragraph of the old file appears
   exactly once in the new one, and that the counts of R-tags and of Tom's quoted strings are unchanged.
2. **Merge restatements.** Each merge (the two Ω paragraphs first) is listed with its before and after, keeping every
   point (R1424), every tag and every quote of Tom's. Withdrawn wording is taken out, not patched (R1235).
3. **Repair references.** Section links by title ("The foundation", "One cycle, one stage, many plays" and the rest),
   the claims table's "where shown" column, part 2's and the physics paper's pointers into part 1, and essays or pages
   that quote a position ("above", "below").

Then a dated account in `docs/files.md` and an SPN entry (no new rule), and the PR merged as usual.

## Checked and not checked

What the passes would check: paragraph preservation (pass 1), tags and quotes (all passes), every internal title link
resolving (pass 3). Not checked: whether the new order reads better. That is Tom's to judge on the result.

## For Tom to decide

1. Abstract first, before the foundation? (Recommended: yes; it is what a reader meets first in any paper.)
2. The central hypothesis after §5, unnumbered, or kept before §0 but trimmed to its statement with a pointer?
   (Recommended: after §5, so the geometry comes before what is built on it.)
3. The DHV's flaws, the thesis in gravity and where the SHV is preferred reduced to pointers into the physics paper?
   (Recommended: yes; they are physics and are held in full there.)
4. Start the work with pass 1 alone, and review before the merges of pass 2? (Recommended: yes.)

## Done

12 December 2026, Tom answered yes to all four. Pass 1 (PR 991): move only, 255 paragraphs kept once each, R-tags and
quotes unchanged. Pass 2 (PRs 992, 993): R1524 merged into R1591; the three assessments cut to pointers to physics §13.4,
every dropped number checked there; the stage and the spin set beside R1636; the foundation's π rows brought to R1633.
h, v and 1 and the thumb turned out to be said in full once each, so nothing to merge. Pass 3 (PR 994): "The
foundation" now "below"; the gravity subparts cited as §7 point to physics §6.4.1–§6.4.2; part 2's "A circle that
cycles" is §5; R1041's two lines meet the play as the paint (R1560, R1632, Tom's "yes"). Before §0: 362 lines, the
Abstract at line 12. Not checked: whether the order reads better.
