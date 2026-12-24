# Can nearness be left out?

24 December 2026 (Tom: "yes, work out whether nearness can be left out"). Under R1824 the first page said what makes a
read's K places alike: a move of the whole relation space, which keeps how near two places are, takes each to the
next. This asks whether the words about nearness are needed. `runs/nearness/check.py`, its output beside it. Nothing
here is evidence about the world, and the wording at the end is ruled since (R1826).

## The answer

**Yes, if a move is said to take reads to reads.** Say that any two places have one read between them, that any two
reads cross in one place, and that a move takes reads to reads. Then nearness comes out and need not be put in. It is
a swap and not a saving: something has to be said of the moves. But reads are the relation space's own, where nearness
brings in a distance that it has not got.

**No, if nothing is said in its place.** Moves that keep the weight alone are not enough.

## With reads taken to reads

Take first a plane of reads where crossing them names the ratios, so that a read is every mixture of its ends (§2; von
Staudt).

1. A step whose K-fold only changes the names is a turn of a and b, with c's part left alone (`plans/swing-third.md`).
2. The three turns could still count one of a as t of b, one of b as t of c, and one of c as t of a. Going once round
   multiplies a by t³. With t not 1 no nearness is kept, and no weight.
3. Naming a as b, and b as a, changes nothing: that is part of "no member is preferred". It forces t = 1 (exact).
4. The steps then keep a² + b² + c², for every K (exact). So nearness is kept, and the rest of R1824 goes through.

**Is such a plane put in besides?** It seems not to be. A continuous plane of reads need not be one where crossing
them names the ratios. But one that has these steps about a, b and c is. The argument:

- The moves of such a plane form a smooth group, a move that leaves four places in general position where they are
  does nothing, and a move that is its own undoing is a reflection, with a centre and an axis (Salzmann; read in a
  survey of his work, arXiv 2310.09209, §3).
- 2K steps about c are such a reflection. The steps never close up (`plans/preferred-place.md`), so the centres of
  these reflections pile up somewhere, and the group has moves as small as one likes.
- It leaves no place and no read where it is, since the steps about c leave only c and the read across it, and those
  about a do not. A group like that belongs to the ordinary plane, or to one other kind, the skew-hyperbolic. In that
  one no three reflections stand as those about a, b and c do.

*(Later the same day: the sketch had a hole. Centres that pile up do not by themselves give small moves; the turns of a
saddle-shaped plane show it. `plans/crossing-source.md` has the argument that does it, with what lies across.)*

The last step is from memory and was put together here, so this part is a sketch and not a proof. The planes with a
group of three dimensions or more are all known (Salzmann 1975, p. 217, read there).

## With the weight alone

Steps can be made that have everything else and not nearness (K = 2, computed):

- all three members alike, and a as b;
- each read between two members taken to itself, with home, the nexus and the far end its K places;
- K steps exactly the quarter turn;
- the even weight kept, by every step, at every place.

Yet over 6,000 steps the distance of two near places is multiplied by e⁷⁰⁸ to e⁷⁴¹ in four runs, where the turn leaves
it as it was. These steps are the turn, seen through a stirring that keeps the weight. They take reads that do not
join two members to lines that are not reads. So "alike in weight" is not "alike", and the page's third thing cannot
end at "all alike".

## And nearness alone

It gives less than it seems to. Moves that keep some nearness are turns up to the names of the places
(`plans/preferred-place.md`). The names of the ratios still come from reads crossing. So reads are needed on either
road, and with them nearness is not.

**Not searched for**: this use of it. The pieces are classical. No new number (R1698).

## Ruled, 24 December 2026 (R1826)

Tom, of the wording offered: "yes, record the ruling and swap nearness for reads".

> The moves need not be said to keep nearness. It is enough that they take reads to reads, any two places having one
> read between them and any two reads crossing in one place. With no member preferred, nearness then comes out. Moves
> that keep only the weight are not enough.

The first page's third thing now says "a move of the whole relation space, which takes reads to reads, takes each to
the next", its first thing that any two places have one read and any two reads cross in one place, and nearness is in
what follows.
