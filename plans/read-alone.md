# The read by itself

22 Dec 2026 (Tom: "the read forces a density, maximum in the center. however the density at the center must be read
uniformly across the read. so we have to combine those two facts about a read."; then "this assembly is elegant. let's
focus on this assembly without the distraction of the write. that is what makes it elegant, we can understand the read
completely without having any idea about the paint"). Exact mathematics, no data: `runs/read-alone/check.py`, its
output beside it. Ruled, R1751.

## The assembly

- **Densest at its centre.** The centre has a side either way, and the density is greatest there.
- **Read evenly.** Every slot holds the same share, and any slot could have been the centre: the read looks the same
  from there.
- **A finite capacity**, K places, with no last place.

And one thing underneath, the paper's own premise (§2; R1741, R1742): a and b recombine linearly.

## What each part does

*Even* and *linear* leave a family. Moving the centre is composing shares, and every linear way of doing it that can
be repeated and undone is s ⊕ t = (s + t + αst)/(1 − γst). The weight it leaves the same from every centre is 1/(1 +
αs + γs²). Two numbers are free.

*Densest at the centre* fixes both. The density's slope at home is −α, so a peak needs α = 0. Its bend is then −2γ, so
a peak needs γ above 0. What is left is 1/(1 + γs²): the Cauchy, with γ only the thumb. No exchange is asked for, no
angle, no total, and nothing is said about the ends.

*The capacity* closes it into a ring, each slot the last one turned and the last turned into the first.

So the two facts and the linear rule are enough. In chat Claude had said that the two facts alone do not pick the
Cauchy. That is so: a bell curve can be cut into K even slots too, but no linear step carries them round. What Claude
had missed is how much the peak does once the rule is linear.

## The two facts are one

Density times width is the same for every slot, so the slots are narrow where the density is high. And the peak is not
a mark on a place. Seen from any other place taken as the centre, the density is greatest there instead, and it is the
same 1 (13,155 pairs of places in fractions, none wrong). Densest at the centre is what an even read looks like when
it is measured by the share from wherever it is centred.

## A hole this fills

The paper chose the turn from among the linear ways because it "reaches every way of standing, the ends included"
(R1686), and because it alone "fixes no end" (R1719). There is another that does both. Let b gain what a loses, the
total kept: a′ = a − t(a + b), b′ = b + t(a + b). It is linear. It takes home off home and the horizon off the
horizon, reaches the horizon from the nexus in one step, and closes into a ring with K even slots. The one share it
leaves alone is −1, which is no way a and b can stand. Its weight is even on the chord, 1/(1 + s)² per unit of s:
Bayes–Laplace.

It is the buckets (R1681): a lot moved from one to the other. And the peak is what rules it out. On the chord its
density is 1 everywhere, with no centre to it, where the Cauchy's is 1 at the ends and 2 at the nexus. About home it
is 4, 1 and 4/9 at −1/2, 0 and 1/2, falling straight through the centre. So "densest at its centre" is what tells a
relation from two buckets, for a pair by itself. With three members the buckets were out already (§2: they miss by up
to 0.139).

R1686's second premise stands if negative shares are counted among the shares left where they were. As the paper had
it, it said too much, and the two places are corrected.

## What the read gives with nothing said of the paint

The nexus and the exchange, once the thumb is put at the nexus. The slots' edges, from K alone. The far end reached in
K steps. No mean. One bit from one read. The ring, its join, and how one calibration goes to another. None of these
asks what falls in a slot. The paint falls in the K slots, evenly or not, and reading does not change it.

## What it does not give

- **The linear rule** is put in for a pair by itself, or comes from the pair being the same with a third beside it
  (R1742).
- **K and the thumb** are left free. That K is finite is the vantage's (R1703).
- **One K fixes its own edges and not what lies between them.** A density with ripples in it, peaked at the centre and
  the same after each of 8 turns, has 8 even slots at the Cauchy's edges and is uneven in 5. "Any place can be the
  centre" says more than "any slot can", and it is the first that gives the Cauchy.
- **Nothing here says that anything in the world reads so.** What can be understood with no paint cannot be shown by
  any paint either (R1695). The completeness and the lack of evidence are the same fact.

## Classical

The pieces are classical: the one-parameter groups of linear fractional maps and their invariant weights; the ratio
law's three kinds (Coleman and McGuinness 1991); the Cauchy as the circle's even weight. That a peak at the centre
picks the turn from among them is two lines of calculus. It was not searched for, and no number here is new (R1698).

The demo is `any-centre.html` (22 Dec 2026; Tom: "make the demo"): the centre moved anywhere, the peak with it and the
K slots even, and the two buckets' rule beside it, even too and with no peak.
