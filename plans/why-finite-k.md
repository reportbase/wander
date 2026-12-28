# Why K is finite

*28 December 2026 (Claude; Tom, asked whether to look for a reason why a read has only a finite number of places:
"yes, look for a reason why K is finite"). `runs/why-finite-k/check.py`, under a second. Exact mathematics and an
argument, so no predictions were written. Ruled the same day, R1926, and in §2, "Why a read has a finite number of
places".*

**The answer.** There is a reason. A read's places each have a next one, to either side, with nothing between. On a
ring with no gap that can only be so for a finite number of them. So "finite" need not be said by itself: it comes with
there being a *next place* at all. The first page says already that the move takes every place "to the next one along".

What is then put in is that a read keeps a place and not a point. The reason for that is that a point is an amount, and
a write keeps one of the K.

It is a swap and no saving. It gives that K is finite, and never which K.

## 1. How it goes

1. *Go from home by the next place, and the next.* Say it never ended. On a ring the places cannot run off, so their
   edges close on some way to stand, and with no gap (R1921) that way is there.
2. *That way has a place of its own.* It lies inside some slot, or starts one. If inside, that slot takes in all the
   edges close to it, and those are endless. If it starts one, that slot has one next to it on the near side, with some
   width and nothing between, and the endless edges should be there. Neither can be. So the row ends, and it ends by
   coming home: K is finite (exact).
3. *A picture.* Put edges at b/a = 0, 1, 2, 4, 8 and on. They never end, and every slot has width. But the horizon is a
   place like another. Give it a slot of any width, from 2 to the 200th out, say, and there are 201 slots before it and
   no more (check B). Endless places need somewhere to pile up, and what they pile up on has no next place.

Places need not be alike for this, nor weigh anything. Where they are alike it is shorter: each is the same share of
the whole, so there are as many as go into it.

*The same by the steps.* One step done again and again either comes home after so many or never does. If it never does,
some of its places fall between home and the first step, so the first step was not to the next place. A step of ½ does
so at the seventh, one of ⅓ at the tenth (check A; classical: Dirichlet, Kronecker).

*The join the other way round.* §5 has it that a finite capacity with no last place must close. This is the other
half: what closes, with no gap and a next place to each, is finite. So for places that each have a next, *finite* and
*closing with no gap* go together.

## 2. What it takes

- *No gap.* Among the fractions alone, edges can close from below and from above on the root of 2 less 1. There are
  endless slots, each with width and a next one to either side, and no fraction is left out (check C). So R1921 is used
  here.
- *Closing.* On an open line the whole numbers mark endless places, each with a next. That reads close is had from
  R1915, or is put in. It must not be taken here from the K steps, or the argument goes round.
- *A next place.* This is what is held.

## 3. Why a next place

A read with no next place would keep a point. Three things were tried as reasons against that.

- *Bits: this fails.* I had offered that a read with endless places would leave endless bits. It would if it kept a
  point. But an answer that may fall anywhere, spread evenly over a third of the ring round where the thing is, leaves
  log₂ 3 bits, the same as three places do, and has no places at all (check D). So finite bits do not give a finite K.
- *What is kept: this is the reason.* A point is an amount: how much b there is to a, told to the end. A write keeps
  which place, one of the K. A place kept has a middle to be put back to, and outlasts any number of knocks under half a
  place. A point has none, and each knock, however small, makes it another point (R1867; check E). So where something is
  kept as one of several, those several have width and a next.
- *More, less or level* (R1915): this helps and does not settle it. A finite number of answers of more or less leaves a
  stretch. Only *level* leaves a point, and then with something that was there already to be level with.

So the reason comes from the write. The read does not say of itself why its places have width.

## 4. What it does not give

- *Which K.* Any K will do, as before (R1803, R1870, R1874).
- *Two or more.* That is separate, and plain: with one place a read leaves nothing told.
- *That nothing is read but by places.* The spread answer above is not ruled out. It is another way to be told
  something, and it is not a read with places. An answer that leans (R1848) is still over K places.

Of what is put in for the read, that there is no fourth member is then the only thing left with no reason.

## Limits

- Argued. The steps in §1 are exact. That what is kept is a place and not an amount is held.
- Classical in kind: that endless places on a closed ring must pile up is Bolzano's and Weierstrass's, and that a finite
  number then do is Heine's and Borel's. From memory, not opened. Whether this use for a read's capacity is found
  stated was not searched for.
- No new number (R1698).

## Ruled, 28 December 2026 (R1926; Tom, asked whether to record it as a ruling and add it to section 2: "Record and add it")

*A read has a finite number of places because each has a next one, to either side, with nothing between. On a ring with
no gap an endless row of them would pile up on some way to stand, and the place there would have no next. That each has
a next is held: a write keeps one of the places, and a point, having no width, is an amount and no place. The bits a
read leaves do not give it, since an answer spread over part of the ring leaves a finite number and has no places. It
says K is finite and never which K. It is a swap, and no premise is saved. Argued.*
