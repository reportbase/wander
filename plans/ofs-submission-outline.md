# A submission version of OFS: outline for approval (27 October 2026)

Tom: "merge it. whats next?", then "yes" to starting the outline for a submission version.

Under R421 OFS is the single source of truth: the submission is drawn from it, says nothing OFS does not, and is fixed
where it differs. Nothing in OFS changes. OFS now runs about 68,400 words (abstract 900; §7 alone 12,500). A journal
submission of about 25 pages is 10,000–12,000 words, so roughly one word in six survives. Every cut below is cited to
OFS (or an arXiv copy of it) as the long version, not deleted from the corpus.

Nothing is written until this outline is approved; the decisions at the end come first.

## The spine

One sentence, OFS's own: *the address scheme and the magnitude met at an address are distinct mathematical roles,
and a geometry can specify the former without determining the latter.* Everything kept serves that sentence or the
chain that gets to it (one length → the circle → the uniform turn's law → the Cauchy as addresses → what no reading
carries). Everything else goes to "the long version".

## Sections, with sources in OFS and target lengths

| § | Title | Drawn from OFS | Words |
|---|---|---|---|
| — | Abstract | Abstract, cut to its first and third paragraphs' claims | 200 |
| 1 | Introduction | §1: the problem, "The separation, in brief", the Results list cut to six bullets, what is not claimed (the last paragraph of §1) | 1,300 |
| 2 | Setting: unit relations, the corner, the method | §2 (unit relations, the cuts table, (P0), (P1)); §4 Proposition 1 with proof; Jaynes's principle as the method (§2 "What we build on", §12.1 in brief) | 1,600 |
| 3 | The reader's circle | §5: Proposition 3 (a)–(c), (e), (g) with proofs; "The order of the chain"; "What V = H names" in one paragraph | 1,600 |
| 4 | The addresses are the Cauchy | §7.1: Proposition 5 (a)–(d), (e) stated with its proof sketched; "Working back from the Cauchy" | 1,600 |
| 5 | The separation of address and payload | §7.2: Theorem 6 (a)–(e) with proofs; the "what depends on what" table from §12.2; "An address is not a payload" | 2,000 |
| 6 | The two sweeps meet at one point | §4: III.20, the landing point ½e^(2iθ), π/2 · 2/π = 1 as H in H; the Cayley transform in two sentences | 800 |
| 7 | What no reading carries | §9: Propositions 8, 11, 13 with proofs; one amount carried in; Roy's survey as the one example | 1,300 |
| 8 | Past the corner, and H as a zoom | §6: Proposition 4 with (S) named as a premise; §8: a fixed K, H as a zoom in one paragraph | 900 |
| 9 | A worked example | §10, the mountain range, steps 1–3 and 6 only | 700 |
| 10 | Discussion | §12.1 (Jaynes, conditional necessity), §12.2 (assumptions and the open questions, shortened), §12.3 related work | 1,300 |
| A | Two classical cases | Proposition 5(f), (g): the lighthouse and Mercator, stated with proofs | 700 |
| — | References | about 40, only those cited in the kept text | — |

Total about 14,000 words with the appendix; the cut to 12,000 comes from §5 and §10 once drafted.

## Left to the long version (cited, not deleted)

- §3's full account of the reader (the five situations, which division, the number line laid twice, static and dynamic,
  the hand and the stained-glass window, the one number a blueprint adds). The submission keeps one paragraph on the
  situations and one on reading against writing.
- §7.3–§7.8 (arrays, shapes as payload, situated and unsituated, what being situated costs, other addresses and
  payloads, what is known) except "An address is not a payload".
- §8 beyond H as a zoom (the floor's depth and the hyperbolic plane, what the height fixes, the corner follows the
  focus, Corollary 6.1).
- §9 beyond Propositions 8, 11 and 13 (units, two ways to represent a thing, reading and writing at length, the towers,
  Proposition 14, the seven capabilities of a blueprint; one sentence on "ratios suffice").
- §11 Applications, Appendix A except the lighthouse and Mercator, Appendix B, special relativity's sky.
- The three-party wedge beyond Proposition 5(e)'s statement, and "More parties".

## Rules kept from OFS

- No ruling numbers, file paths, standings or revision history (R202); no failed tests (R206–R208).
- Nothing against the number line or the writer (R478); no claim about other work's results or their impact (R364).
- The reader has only the thumb, a pivot and a picked point (R1633: it holds no H either); V and c are a writer's or a
  two-axis drawing's (R533).
- Every interpretive step marked as ours, as OFS marks it now (reviews 26, 33, 34).
- Where drafting finds OFS unclear or wrong, OFS is fixed first and the change carried out (R421).

## Decisions for Tom

1. **Venue and audience.** It sets the length, the citation style and how much probability or geometry to assume. My
   suggestion is a mathematics or probability journal with a foundations bent, which fits Theorem 6 and Jaynes. A
   philosophy-of-science journal is the other fit, but it would want §3's account of the reader kept, not cut.
2. **The spine.** The address/payload separation (above), or "ratios suffice, a blueprint adds" (R530's spine for OFS).
   I suggest the separation as the spine, with "ratios suffice" as one paragraph of §7, since the separation is what
   the theorems prove.
3. **§3's account of the reader.** R203 says never to fold it into a short table in OFS. For the submission I propose two
   paragraphs and a pointer to the long version; OFS keeps it whole.
4. **The author line.** OFS reads "Tom Brinkman, with Claude". Most journals do not accept an AI as an author and ask
   for AI assistance to be disclosed in the acknowledgements or methods instead. I suggest "Tom Brinkman" with a
   disclosure line; your call.
5. **Where the long version lives.** Citing OFS as "the long version" works best if it is public with a stable link
   (arXiv, Zenodo, or the GitHub file at a tagged commit).

## Decisions (27 October; Tom: "go with suggestions")

1. Venue: a mathematics or probability journal with a foundations interest.
2. Spine: the separation; "ratios suffice, a blueprint adds" one paragraph (§8).
3. §3's account of the reader: two paragraphs in the submission; OFS keeps it whole.
4. Author line "Tom Brinkman", AI assistance disclosed in the acknowledgements.
5. The long version cited at its GitHub path on `main`; a tagged commit or an arXiv copy is for Tom to make.

## Drafted

`papers/ofs-submission.md`, about 9,300 words before the references (39 entries), drawn from OFS under R421. Its section
order differs a little from the outline: the separation (§6) comes before the two sweeps (§7), and what no reading carries
(§8) before the lay past the corner (§9). Propositions are numbered in order, so they differ from OFS's:

| submission | OFS |
|---|---|
| Propositions 1, 2, 3 | Propositions 1, 2, 3 (3's parts (a)–(c), (e), (g) as (a)–(e)) |
| Proposition 4 | Proposition 5 ((a)–(b), (d) as (c), (e) as (d)) |
| Theorem 5 | Theorem 6 |
| Propositions 6, 7, 8 | Propositions 8, 11, 13 |
| Proposition 9 | Proposition 4 |

Nothing in it is new to OFS; where they differ, OFS stands and the submission is fixed.

## Review 38 (28 October)

A fresh referee read of the draft alone (`plans/ofs-review-38.md`): 4/10 as a mathematics paper, the theorems elementary
and classical, the contribution the reading. Tom, with the recommendation: aim it at a foundations of probability or
philosophy-of-probability journal. The errors it found were fixed in OFS first and carried here.

## A reading paper (28 October)

Tom: "Maybe, because this is a reading paper, not an original math paper, it needs more background, context and
discussion of the potential impact of the new framing." Plan, OFS first each time: (1) background, how the Cauchy is
usually read and the indifference debate (done, R554); (2) "What the reading changes", worked cases (water and wine, the
marginalization paradox, Bertrand from a standpoint, median not mean for directions); (3) a discussion of consequences,
phrased as consequences and open questions (R364). Target about 13,000 words; proofs may move to an appendix. The
lighthouse and Mercator appendix stays out (Tom: "leave light house and mercator out.").
Steps 2 and 3 done (R555): "What the reading changes" at the end of §6, "What would follow" in §11; about 12,900 words.
