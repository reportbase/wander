# Does crossing have to name the ratios? The source, and the step it needed

24 December 2026 (Tom: "yes, look for the source"). R1826 and R1827, and R1828 (`plans/one-across.md`),
argue where reads crossing name the ratios. That any continuous relation space with the first page's steps is of that
kind was a sketch (`plans/nearness.md`), partly from memory. This looks for the theorem, and works out what has to be
shown before it can be used. An argument on paper, with no script. Nothing here is evidence about the world.

## The answer

**The theorem is Salzmann's, and it was found and read.** H. Salzmann, "Homogene kompakte projektive Ebenen", *Pacific
J. Math.* 60(2), 1975, 217–234. In a continuous plane of reads, if the moves carry any place to any other, the plane
is the ordinary one: Desargues' theorem holds, and crossing names the ratios. For planes such as ours, where a read is
a ring, he states it on p. 217 as already known: a group of moves that reaches every place from every place holds a
compact simple one that does so too, and from such a group Desargues follows. A survey (Löwen, *Helmut Salzmann and
his Legacy*, arXiv 2310.09209, §3) says how: the compact group is the turns of space, a move that is its own undoing
is a reflection with a centre and an axis, and matching centres and axes gives the map to the ordinary plane.

**What it asks is that every place be reached, exactly and not only nearly.** The first page's steps give that, by the
argument below. It uses the clause that every home has something across from it, which the old sketch did not use.

**The old sketch had a hole.** It said: the reflections' centres pile up, so there are moves as small as one likes.
That does not follow. In the turns of a saddle-shaped plane there are endlessly many reflections whose centres pile up
at the edge, and no small moves at all. What stops it is that a centre and its axis can never come together, and that
is what "nothing lies across from itself" says.

## What is assumed

- **The places and reads.** Any two places have one read, any two reads cross in one place, both changing without a
  jump, and a read carried on until it comes home is a ring. (The sides count, R1827.)
- **What lies across.** On each read every place has another across from it, never itself; this changes without a jump;
  a move carries it along; and a, b and c are across from each other. This is what the first page puts in
  (R1828). That any two reads cross comes out of it too, by an argument that does not use the ratios
  (`plans/one-across.md`).
- **Two steps.** A move α takes the read of a and b to itself, and its first K goes, K ≥ 2, take a through K separate
  places and then to b. A move β does the same for b and c. K goes change only the names and sides, so K goes of α
  take a to b, b to a and c to c, and four times K goes change nothing. The same of β, with a left where it is.

Not assumed: that naming a as b changes nothing, nearness, a weight, or that crossing names the ratios.

## The argument

Write Σ for all the moves that can be made from α and β, with every move they come near. The moves of such a plane
form a Lie group, a move that keeps four places in general position is no move, and a move that is its own undoing is
a reflection, with a centre and an axis (Salzmann 1975 p. 217; the survey §3). Σ is a closed part of that group.

**1. 2K goes of α are the reflection at c, its axis the read of a and b.** On the ring of a and b, α cannot turn the
ring round: then two goes would be none, and K goes would not pass K separate places. It is of finite order, so on the
ring it is a turn, of order 2K exactly, since a has more than K places on its way round and is home after 2K. So K
goes keep no place of the ring. If 2K goes were no move at all, K goes would be a reflection, and its axis would meet
the ring in a place it keeps. So 2K goes are a move, they are their own undoing, they keep the whole ring, and they
keep c. That is the reflection at c. α goes in either order with it, so α keeps c too. No go of α but a multiple of 2K
keeps any other place: the read through c and such a place would meet the ring in a place that is kept. The same holds
for β and a.

**2. On each read, what lies across from c is where the read meets c's axis.** The reflection keeps every read through
c, and on it only c and the place on the axis. What lies across is carried along, so it is one of the two, and it is
not c. The same goes for every place g(c), g in Σ.

**3. Reflections do not run away.** Let places p in Σ's orbit of c come near a place q, and their axes near a read L.
Then q is not on L: else take another read M through q, and reads through the p coming near it. On each, what is
across from p is where it meets p's axis (2), and these would come near q, so q would be across from itself on M.

The reflections at the p then come near a reflection at q with axis L, along a part of the sequence. Take a ring J
round q, clear of q and L, with the disc D inside it. Suppose places of J, one for each p, have images that settle
clear of q and L. With p and two places of its axis each makes four in general position, and their images settle to
four such. So the moves settle to a move (*four places*, below). If there are none, the image of J, being in one
piece, is drawn to q or to L.

- *To q.* D is taken inside itself, strictly. A second go takes it further in. But two goes are none.
- *To L.* The image of D holds p, which is kept, and its edge is out near L, so it holds D strictly inside it. Go again,
  and D holds its own image strictly inside. That is the first case.

What they settle to is of order two and not no move, since a Lie group has no small groups in it. So everything the
orbit comes near has a reflection in Σ, with an axis that misses it.

**4. Σ is not finite, and has small moves.** The orbit of c holds b and a, since β takes b to c in K goes, and α takes
a to b. It also holds α(a) and β(b), and a, c, α(a), β(b) are in general position. If the orbit were finite, a part of
Σ of finite index would keep all four and be no move, so Σ would be finite. A finite group of moves of these places is
the same, up to names, as a finite group of turns of the ball (classical: Kerékjártó 1919, Eilenberg 1934). A finite
group of turns that holds one of order 8 or more has one axis for all such turns. α and β have order 4K ≥ 8 and keep
different places. So the orbit is infinite and piles up somewhere. By 3 two reflections at different places come as
near each other as one likes, so Σ has moves as small as one likes. A closed group in a Lie group with such moves
holds a connected part Σ° of dimension 1 or more.

**5. The orbit of c has room round it.** Σ° is carried to itself by Σ. If Σ° kept c it would keep every place of the
orbit, four in general position among them, and be nothing. So Σ° moves c along something of dimension 1 or 2. Say 1,
a line or a ring through c. α takes it to itself and keeps c (it is taken as a line or ring by itself, however it lies
among the places). A map of finite order on a line or ring that keeps a place is nothing when done twice. So α twice
would keep places near c other than c; but by 1 it keeps none, since 2 < 2K. So the dimension is 2, and the orbit is
open: with any place it holds all places near enough.

**6. The orbit is everything.** Let q be a place the orbit comes near. By 3 there is a reflection at q in Σ, and
reflections at places p of the orbit come near it. In a Lie group, moves of order two near enough to one another are
carried to one another by a move of the group: if one is the other followed by exp X, X small, then exp(X/2) does it.
A move that carries the reflection at q to that at p carries q to p. So q is in the orbit. The orbit is then open, and
holds all it comes near, and the places are in one piece. So it is every place.

**7. So Salzmann's theorem holds.** The plane is the ordinary one, and crossing names the ratios. Σ is then the turns
of space, up to names, and nothing more. It is not all the moves that take reads to reads, since those that keep c do
not all keep the read across from it. No connected group lies between the turns and all of them, and no move outside
the turns goes with the turns as a whole. So the steps are turns, and nearness comes out. A third step, about b,
carries what lies across along too, so it is one of these turns, and one of a counts as one of b, of b as one of c,
and of c as one of a.

*Four places.* If moves g take four places in general position, themselves settling, to four that settle to four in
general position, then along a part of the sequence they settle to a move. Kummetz (1999, *J. Geometry*, "Convergence
of automorphisms of compact projective planes", abstract read) has it where the moves settle place by place: they
settle evenly, to a move, exactly when what they settle to has four such places in it. For reads that are rings it can
be seen directly. Four places give the read through two of them a nought, a one and an adding, which goes one way
along it and changes without a jump. Halve one again and again: the halves go to nought, since where they settle is
its own double. Add a half to itself, always on the same side: the sums pass every place. So these places leave no
gap, for whichever four one begins with, and each is carried to the like place of the other four. The moves go one way
along the read, so they settle on all of it, and on a second read likewise.

**Checked.** A second reader, another Claude briefed to break it, went through every step. None was found wrong. Step
1 had used that α keeps c before it was had, and steps 3, 5, 6 and 7 and the lemma needed the details now in them.
That is not a mathematician's review.

**In standard terms.** `papers/crossing-note.tex` (and `.pdf`), 24 December 2026 (Tom: "yes", to writing it out for a
specialist to check): three pages, theorem, proof and three questions. It asks less than the above: what lies across
need not be mutual, nor a, b and c across from each other, since both come out. Another Claude, briefed to break the
note and not shown this plan, found no step wrong. It found one source cited for more than it proves (finite groups; now
Kolev 2006), one careless remark and four small gaps, all put right. It worked out that in the ordinary plane two steps
are turns with nothing said of what lies across. Still no mathematician. The same day the note was made four pages, this
its Theorem B and R1830's argument its Theorem A (`plans/k-for-across.md`).

## What it changes

- The sketch in §2 "What a move has to keep" becomes an argument resting on a named theorem. R1826, R1827, R1828 and
  `plans/one-across.md` stop leaning on a guess about which planes there are.
- *Naming a as b changes nothing* is not needed to set t = 1 (§2, R1826). What lies across does it.
- One K is enough, and the steps of two of the three reads. The two need not have the same K.
- "No place is preferred" is exact: the steps and what they come near take any place to any other.

## What is known, and what was looked for

Salzmann's paper was read in the introduction, the theorem and the proof that the moves are locally compact (pp.
217–223); the survey in §3; Kummetz in abstract. Not opened: Salzmann 1958 and 1962 (*Math. Ann.* 145, 401–428), where
the case of rings is proved, and the book *Compact Projective Planes* (1995), which others cite for the general
theorem (63.8). Six web searches found no statement of steps 1 to 6 as put here, with a place's across in place of
"every place is reached"; a specialist may know it. The pieces are classical. No new number (R1698).

**Not shown.** Whether other planes would be possible without what lies across. In the ordinary plane two steps are
turns without it. Nothing was found that settles it for others.

## Ruled, 24 December 2026 (R1829)

Tom, of the wording offered: "yes, record the ruling and replace the sketch".

> That crossing names the ratios need not be put in. It is enough that reads join and cross without a jump, that on each
> read every place has another across from it, never itself, and that the moves carry it along. The steps of two reads,
> with what they come near, then take any place to any other. By a theorem of Salzmann's the relation space is then the
> ordinary one, where crossing names the ratios.

*Reads and Writes* §2 "Crossing names the ratios" gives the argument in short, in place of the sketch. The first page's
third thing now names what had been used unsaid, that a move carries what lies across along with its home.
