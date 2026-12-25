# Salzmann 1962, read, and our argument checked against it

25 December 2026 (Tom: "yes, read Salzmann 1962 and check our argument"). H. Salzmann, "Kompakte zweidimensionale
projektive Ebenen", *Mathematische Annalen* 145 (1962), 401–428, read whole, in German, from Göttingen's open scan
(gdz.sub.uni-goettingen.de, volume PPN235181684_0145). Nothing here is evidence about the world, and no number is new
(R1698).

## The answer

**What the first page rests on holds, and is proved in this paper.** Three things came of reading it.

1. **The theorem is as we cite it, and stronger.** Hauptsatz 4.3: a closed continuous plane of reads is the ordinary
   one if its moves carry any place to any other, and also if some closed lot of moves in one piece is not commutative
   or has two or more free numbers. That lot is then the turns.
2. **For an even count, the first page's case, the last step is Salzmann's.** Satz 5.5: a plane where every place is
   the centre of some central move is the ordinary one. Read with places and reads swapped, which 1.3 allows, it says
   the same of a plane where every read is an axis. Going once round a read by its K steps and K more is a move with
   that read as its axis (`plans/k-for-across.md`, step 2). So the ordinary plane follows at once. We had said of this
   "not found stated": **it was stated in 1962**, and only the step from the K places to the axis is ours.
3. **The long list of planes is not needed.** R1842 and `papers/k-note.pdf` lean on Salzmann's list, which was read
   only as two later surveys give it. The theorems of this paper do in its place ("Without the list", below).

## What each of our facts rests on now

| Fact | Where we had it from | In this paper |
| --- | --- | --- |
| A plane whose moves carry any place to any other is the ordinary one | 1975, p. 217, as known | proved, Hauptsatz 4.3(a) |
| A move that is its own undoing is a reflection, with one centre and one axis | 1975, p. 217, which speaks of planes of more than four dimensions; our notes prove it | Folgerung 2.4, for this kind of plane |
| A move that keeps four places, no three on a read, is no move | the surveys | Folgerung 2.3 |
| Every move keeps some place and some read | not used | Satz 2.6 |
| The moves are a Lie group, with lots that can be counted off | 1975, p. 217 | Satz 4.1, Satz 3.3 |
| Reflections come together just when their centres and axes do | argued by us (`plans/crossing-source.md`) | Satz 3.5 |
| What holds of places holds of reads | used | Bemerkung 1.3 |
| Every read an axis makes the plane ordinary | "not found stated" | Satz 5.5, read for reads |
| The list of planes with three or more free numbers | two surveys | **not in it**: promised for later papers (pp. 402–403) |

Satz 5.5 rests in part on two theorems of his of 1958 (*Archiv der Mathematik* 9, 447–454), which were not opened.

## The even count, in standard terms

Let P be a compact two-dimensional projective plane, and for each line L let σ_L be a collineation that fixes L and
whose orbits on L all have 2K_L points. Then h = σ_L to the power 2K_L fixes every point of L. If h were 1, σ_L to the
power K_L would be an involution that moves every point of L. But an involution has an axis (2.4), which is L or meets
L. So h is a central collineation with axis L, other than 1. Every line is an axis, so P is the real plane (5.5 for
the dual plane).

*The turns too.* Let a group G hold the σ_L and carry along what σ_L to the power K_L does on L; write ι_L for that.
Let γ in G be central, with axis M and centre c. On a line N through c other than M, γ goes in either order with ι_N,
so it fixes ι_N(c), which is not c and so is where N meets M; and c is not on M. So the centre tells the axis, and the
axis the centre. Hilfssatz 5.6 (dual), 5.9 and 5.7 then say that G is all the turns, SO(3), exactly. This replaces
steps 3 to 7 of `plans/k-for-across.md`, which stand beside it as a longer way.

## Without the list

Take what R1842 takes: every read closes, and has a move of the whole that keeps it and leaves none of its places
where it was. In standard words: every line L is mapped to itself by a collineation σ_L with no fixed point on L.
*Then P is the real plane.* All that is used is in this paper, with plain facts about Lie groups.

**In plain words.** The small moves keep no place and no read, as before. So they are a lot of a known sort: either
they hold a closed lot with room to turn, and Salzmann's theorem gives the ordinary plane, or they are the moves of
the saddle. In the second case each point of the saddle has its half turn, which is a reflection with a centre. The
centres of the half turns along one straight path of the saddle all stand on one read. That read's own move has to
keep the path. If it keeps a point of the path, it keeps that point's centre. If it slides the path along, it keeps
the place the centres run up to at the far end. Either way it keeps a place of its read, which it may not. So the
second case is out.

**In full.** Γ is all the collineations, S the small ones: its identity component.

1. *S is not 1.* L is the only line σ_L maps to itself, since another would cross L in a fixed point. So there are
   more σ_L than can be counted, and Γ has only countably many pieces (3.3, 4.1).
2. *A normal subgroup A of Γ, not 1, keeps no point and no line.* Say A fixes p. For any line L through p, A fixes
   σ_L(p) too, another point of L, and so keeps L. So A keeps every line through p, and in the same way every line
   through σ_L(p), and so fixes every point off L. Then A is 1 (2.3). Say A keeps a line M. For another line N,
   σ_N(M) is not M (1), and A keeps both and so fixes where they cross.
3. *S is semisimple.* If not, let A be the last term, short of 1, of the derived series of its radical: connected, abelian,
   normal in Γ. (It need not be closed.) Let T be a one-parameter subgroup of A, not 1, and X the points T fixes. X is
   not empty: the fixed points of T's half, quarter and so on are not empty (2.6) and close down on it. A maps X to
   itself. X has no four points with no three on a line (2.3). So if X is finite the connected A fixes each of its
   points, and if not then all of X but at most one point is on one line, which A keeps. Both are against (2). (Take
   three points of X not on one line. Every other lies on a side of their triangle, so some side holds three. Two points
   of X off that side would make four such points with two on it.)
4. *S has no centre.* What a central ζ, not 1, fixes is not empty (2.6), S maps it to itself, and it has no such four
   points. As in (3), S fixes a point or keeps a line.
5. *So P is the real plane or S is PSL₂(R).* S is a product of simple groups with no centre. Let C be a maximal
   compact subgroup; it is connected. If it has two dimensions or more, 4.3(d) gives the real plane. A compact simple
   factor gives C at least three. A factor that is not compact gives it at least one, and just one only for PSL₂(R),
   since the rest of its algebra is moved irreducibly by that one, and so has dimension two. So what is left is one
   factor, PSL₂(R).
6. *S is not PSL₂(R).* If it is, Γ acts on S by conjugation, and so on the hyperbolic plane H by isometries: write γ̄
   for γ's. The half turn about a point x of H is an involution, so a reflection of P (2.4). Let z(x) be its centre.
   Then γ z(x) = z(γ̄x), and z is continuous (3.5).
   - *z takes no value twice.* The rotations of H about x go in either order with x's half turn, so they fix z(x).
     Rotations about two points make all of S. So z(x) = z(y) would be a point S fixes.
   - *z takes a geodesic g into one line.* Let x_t run along g by length. The half turns about x_0 and x_t both keep
     the line through z(x_0) and z(x_t), so it holds z(x_kt) for every whole k. So these lines are one line for all
     fractions of t, and by continuity it holds the whole of z(g). Call it L_g.
   - *Two geodesics have two lines.* If g and g′ had one, each geodesic that crosses both at different points would be
     taken into it as well. So a piece of H with room round it would go into a circle, one to one and continuously,
     and it cannot.
   - *The end.* Let σ be the move of L_g. It takes L_g to the line of σ̄g, so σ̄ takes g to itself. If σ̄ fixes a
     point x of g, σ fixes z(x), on L_g. If not, σ̄ takes x_t to x_(t+a), with a not 0. As t grows z(x_t) goes one way
     round the circle L_g, without coming twice to one point, so it comes up to a point e. Then σ(e) = e. Neither may
     be. ∎

**Where the bent planes fail.** Those of the list with these moves do reach step 6, so it is needed. There a line
that crosses the ring has no such move, and a line that misses the ring has one (a turn about its pole). So "every
read" cannot be weakened to a lot of reads with room round it.

**What it gains.** The list goes, and with it the need for the book *Compact Projective Planes*. The counts of
`plans/odd-count.md` stand beside this as before. What is still leaned on is Hauptsatz 4.3, read here with its proof,
which itself uses the theory of Lie groups (Montgomery and Zippin).

**Read for a break.** Another Claude, briefed to break both arguments, with the scans before it, found no false step,
no circle and no counterexample. It checked each fact against its page and asked for sentences where a step was
short; they are in. It gave the shorter proof used above that two geodesics have two lines. No mathematician has read
it.

## What is ours, and what is not

- *Salzmann's:* the theorem on moves that carry any place to any other; that every read an axis is enough; that a
  plane whose moves keep no place and no read is the ordinary one or one of the bent planes with PSL₂(R) (his later
  papers, read of only in surveys). Steps 1 to 5 come to this last by a shorter road, for the case at hand.
- *Not found stated:* that a move on every read which leaves none of its places where it was is enough. A thin search
  still, and a specialist may know it.

## What it changes

- **The message to Rainer Löwen should wait for a new note.** The present one says that it rests on the list, and
  asks whether an even count's theorem is known. It is, but for one line. The note should give the even count as a
  corollary of Satz 5.5, and the general case by the argument above.
- *Reads and Writes* now cites this paper for the theorem, and gives Salzmann the even count's last step. Its argument
  for R1842 is as it was, by the list.

**For Tom.** A wording that would replace R1842's last sentence, "Argued, not proved, and it leans on Salzmann's list
of planes":

> Argued, not proved. For an even count it follows at once from a theorem of Salzmann's (1962), that a plane where
> every read is the axis of a move is the ordinary one. For the rest it leans on his main theorem of that year, and no
> longer on his list of planes.
