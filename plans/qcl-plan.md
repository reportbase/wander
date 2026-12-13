# QCL: quantum paradoxes, classed before looking

*Plan, predictions and kills written 13 December 2026 (Claude; Tom: "yes, write the classification plan", to the open
item that ends the physics paper's "What quantum mechanics calls weird" and SPN's entry for it: "Not yet checked: a
fixed list of the textbook paradoxes, each classed before looking"). The list was fixed before any entry was read: only
the section's wikitext was fetched, and of it only the names and the first sixty characters of each line were printed.
No article was opened. Nothing above the "Runs" line is edited after the run. This is a test of a reading by
classification, not a measurement (R1530): its evidence is how a list the corpus did not choose falls into bins the
corpus fixed beforehand.*

## The question

The reading (physics §13.3, "What quantum mechanics calls weird"; SPN, 11 Dec 2026) says much of what quantum mechanics
calls weird is the read's Cauchy met by a vantage that expects a held whole, and that the reading stops at numbers no
framing moves, such as Bell's correlations. A reading that classes the paradoxes it already knows can fit anything. This
run takes a list it did not choose, fixes the bins and the rule first, writes down a guess for each entry from its name
alone, then classes each entry from its own article and has a second classifier do the same blind.

## The list, fixed

Wikipedia, "List of paradoxes", section "Quantum mechanics", revision 1389515444 (fetched 13 December 2026 through the
MediaWiki API, `action=parse&oldid=1389515444&section=16&prop=wikitext`; the JSON's sha256
`df77d9316e96072a10c720fe6b77a92656fb9bc3976ec5a3d2bbcdaf03458678`; licence CC BY-SA 4.0). Its sixteen entries, in
its order:

1. Aharonov–Bohm effect
2. Bell's theorem
3. Double-slit experiment
4. Einstein–Podolsky–Rosen paradox
5. Extinction paradox
6. Hardy's paradox
7. Klein paradox
8. Mott problem
9. Quantum Zeno effect
10. Schrödinger's cat
11. Uncertainty principle
12. Wigner's friend
13. Quantum Cheshire cat
14. Hartman effect
15. Scharnhorst effect
16. Interaction-free measurement

None is dropped or added. An entry is classed by what its own Wikipedia article (the lead and its first section, as of
the run's date) says is paradoxical.

## The bins, fixed

- **(a) A demand the read cannot meet.** The paradox asks for a value, a total or a record that a read does not hold:
  a value before measurement (R1605), a whole held at once (R1607), an outcome without the cycle's write (R1620). It
  dissolves when that demand is dropped, with no new physics.
- **(b) A feature of the stage.** What is called paradoxical is part of the stage as the rulings already give it: the
  half-angle sweep and Born's weight at one slope (R1557, R1626), the pick giving the whole sweep (R1590), the pivot a
  choice (R1626), the ray's one free factor and its phase carried along a path (R1631). It needs no added rule.
- **(c) A number no framing touches.** What is called paradoxical is a number (a correlation, a cross-section, a rate,
  a time, a speed) that both vantages compute alike (R1615), and the reading leaves it as surprising as it was.

**Rule.** An entry goes in (a) or (b) only if the rulings named there dissolve it as they stand; a reading that would
need a new rule puts it in (c). If an entry has both a demand or stage part and a number, its bin is the one for what
its article calls paradoxical. Each class is written with one sentence of reason and the rulings it uses.

## Guesses from the names alone (written now)

1 (b), 2 (c), 3 (a), 4 (a), 5 (c), 6 (c), 7 (c), 8 (a), 9 (a), 10 (a), 11 (a), 12 (a), 13 (a), 14 (c), 15 (c), 16 (a).
That is nine in (a), one in (b), six in (c).

## Predictions

- **C1 (much is (a) or (b)).** At least 8 of the 16 are classed (a) or (b).
- **C2 (the reading stops where it said).** Bell's theorem is classed (c), and at most 7 entries in all are (c).
- **C3 (the names did not mislead).** The run's class agrees with the guess above for at least 12 of the 16.
- **C4 (the classes are not Claude's alone).** A second classifier, a fresh agent given this plan's list, bins and rule
  but not the guesses or Claude's classes, agrees with Claude's class for at least 12 of the 16, and agrees on C1's
  count to within 2.

**Kill KC:** C1 under 8; C2 with Bell's theorem not in (c) or more than 7 in (c); C3 under 12; C4 under 12, or its
(a)+(b) count more than 2 from Claude's.

## What it would and would not show

Not killed: on a list the corpus did not choose, at least half the quantum paradoxes are a demand a read cannot meet or
a feature of the stage, as the rulings stand, and the rest are numbers that both vantages share, Bell's among them; two
classifiers agree. That moves the reading from "applied to the cases it was built on" to "applied to a fixed list". It
stays a reading, kind Q in §13's table at most. It would not show any quantum number changed (R1615), that the SHV is
preferred in quantum mechanics (R1627), or that the stage explains entanglement.

Killed in C1 or C2: the reading covers less than it claims, and §13.3 says so. Killed in C3 only: the guesses were
poor, which is about the names, not the reading. Killed in C4: the bins are not sharp enough to be applied by another
reader, and the classification is not evidence.

## Runs

(Results below this line.)

### Run 1 (13 December 2026; Tom: "yes, run QCL"): C4 killed, C1–C3 not

The sixteen articles fetched through the MediaWiki API (`runs/qcl/articles.txt` names each revision), each cut to its lead
and first section. Claude's classes (`runs/qcl/claude-classes.md`) were written to file before the blind classifier's
report was read; the blind classifier (`runs/qcl/blind-classes.md`) was a fresh agent given the list, bins and rule but
not this file.

| # | entry | guess | Claude | blind |
| --- | --- | --- | --- | --- |
| 1 | Aharonov–Bohm | b | b | b |
| 2 | Bell's theorem | c | c | c |
| 3 | Double slit | a | a | a |
| 4 | EPR | a | a | a |
| 5 | Extinction | c | c | c |
| 6 | Hardy | c | **a** | c |
| 7 | Klein | c | c | c |
| 8 | Mott | a | a | a |
| 9 | Quantum Zeno | a | **b** | **c** |
| 10 | Schrödinger's cat | a | a | a |
| 11 | Uncertainty | a | **c** | c |
| 12 | Wigner's friend | a | a | **c** |
| 13 | Quantum Cheshire cat | a | a | a |
| 14 | Hartman | c | c | c |
| 15 | Scharnhorst | c | c | c |
| 16 | Interaction-free | a | **b** | **a** |

- **C1 not killed** on Claude's classes: 10 of 16 in (a) or (b) (7 a, 3 b). On the blind classes it is 7, which would
  have killed it.
- **C2 not killed.** Bell's theorem in (c) in both; Claude's (c) count 6, the blind 9.
- **C3 not killed,** at its threshold: Claude's classes agree with the name-only guesses on 12 of 16 (off on 6, 9, 11, 16).
- **C4 KILLED.** The blind classifier agrees with Claude's class on 12 of 16 (the threshold), but its (a)+(b) count is 7
  against Claude's 10, a difference of 3, beyond the 2 allowed.

The four disagreements: Hardy (Claude (a), the article's paradox is the inferred paths; blind (c), its 1/16 is Bell's
kind of number); quantum Zeno (Claude (b), Born's weight flat at the pivot, each write re-setting it; blind (c), the
suppression needs short-time dynamics no ruling supplies); Wigner's friend (Claude (a); blind (c), the rulings do not
settle whether the friend's write is a write for Wigner, so a new rule would be needed); interaction-free measurement
(both (a) or (b), Claude (b), blind (a); this one does not move the count). Every disagreement that moves the count goes
from Claude's (a) or (b) to the blind (c).

**What it shows.** On a list the corpus did not choose, the two classifiers agree that six entries are a demand a read
cannot meet (double slit, EPR, Mott, Schrödinger's cat, the quantum Cheshire cat, and interaction-free measurement in
(a) or (b)), that Aharonov–Bohm is the stage, and that Bell, extinction, Klein, uncertainty, Hartman and Scharnhorst are
numbers no framing touches: seven of sixteen in (a) or (b) by agreement, six in (c), three in dispute. The bins are not
sharp enough for the classification to count as evidence at the strength the plan asked: a second reader, applying the
same rule, puts three of Claude's ten into (c), and C4 is killed by its letter. The supportable statement is narrower
than §13.3's "much": about seven of sixteen textbook quantum paradoxes dissolve under the rulings as they stand, about
six are numbers both vantages share, and the rest turn on whether a ruling covers them (the pivot beyond spin, the
friend's write). A reading, tested and partly failed.
