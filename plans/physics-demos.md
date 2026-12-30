# The physics paper's results, shown

30 December 2026. Tom: "physics paper needs demos". The paper is *Reads and Writes in Physics*,
`papers/reads-and-writes-physics.md`; the demos of *Reads and Writes* itself are in `plans/claim-demos.md`, whose
opening says what makes a good one, and it holds here: a thing everyone knows, something of the visitor's put in, right
or wrong at a glance, one button that takes away one thing it rests on, and a figure with every case at once. No text on
a page but its title, controls and figures, and a link to the physics paper.

**What a demo here is for** (30 December, Tom: "the physics is classical, we just show that it can be there are more
than one way to get there."). The physics is classical, and a demo does not test it or offer it as ours. It shows two
ways to one answer, side by side: the usual one, which has the amounts, and the one that reads how things stand. The
visitor sees that they come to the same thing, and what each has to be given. Often the second way is classical too, as
it is in the first page (Lee 1976), and then that is said. The two are not two pieces of evidence: they start from the
same premises. Where only one way gets there, or the two ask different things, the page shows that instead. A demo is
never evidence: the paper's evidence is its runs.

The list, in the paper's order. It is not all of the paper: §9's slots on measured data and §11's failures have not been
gone through.

| The result | What shows it | Does it break when a part is taken away? |
| --- | --- | --- |
| Two looks a tick apart tell when a coming thing arrives, with nothing else known (§4.1) | `two-looks.html`; `approach.html`, walked | yes: one look; two angles; a train that brakes or speeds up |
| A bounce's ticks, counted, tell its size, and its looks do not (§4.1) | `how-high.html` | yes: the Moon taken for the Earth; the small one's film slowed |
| A moving sky crowds ahead, and the speed is had from directions alone (§5.1) | `boost-sky.html` | not looked at |
| Two boosts joined leave a turn (§5.3) | `plane-sphere.html`, `euler.html`, in passing | none |
| A lamp's light falls as the square because it covers fewer directions, each as bright as before (§6.1, §6.2) | `thin.html`, `pinhole.html`, `thumb-sphere.html` | not looked at |
| Counts by brightness need no distance (§6.3) | `sky.html` | not looked at |
| A buried thing's depth is had from how wide its pull's curve is, with no mass known, until something else lies near (§6.4.4) | `buried-pipe.html` | yes: the ground's weight guessed, for the usual way alone; a second pipe beside it, or a tank for the pipe, for both |
| The most is passed on when the two are equal: a ball to a ball, a source to its load (§6.5) | `middle-ball.html` | yes: the middle ball away, too light or too heavy; balls of clay |
| How far off a thing is, from two standpoints (§7.1) | `tree-sights.html`, `head-turn.html`, `parallax.html` | yes, on `tree-sights.html`: the same spot twice; the paces not counted |
| Turning measured parallaxes over into distances and averaging them goes wrong (§7.2) | `average-first.html`; `parallax.html`, in part | yes: the lines that never meet thrown out; a sight that is a little off |
| A loop of links that does not close says one is wrong, and loops that share links say which (§7.3) | `bad-link.html`; `ladder.html` has the rungs | yes: three sticks; two cards that agree; all of one stick's cards |
| What gets through two polarizers is a share told by how they stand, and a third put between lets light through again (§8.1, §8.4) | `third-glass.html`; `many-rings.html`, for a spin | yes: the third on top or underneath; light that is only sifted and leaves a glass as it came |
| A direction carried round a loop comes back turned by the area gone round (§5.4, §8.5) | `arrow-round.html` | yes: set by a compass |
| Two balls touch when their two radii, each over the distance, add to 1, and a small fault in the aim grows at each hit (§10.1) | `pool.html`, `pool-infinite.html`, `moon.html` | to make, for the aim |
| Where the two vantages part (§13) | none yet | to be read for a case that can be shown |

None of those still to make has its two ways written down yet: the fault in the aim (§10.1) and §13's.

## 1. When will it get here? (`two-looks.html`)

30 December. §4.1, time to contact is the reading over its rate (Lee 1976).

**What it shows.** Two ways to when a train comes. The usual one lays a tape from the camera to the train and cuts it
into pieces of how far the train came in a tick. The other has only the camera: how large the train looked, cut into
pieces of how much it has grown since. Each has as many pieces as there are ticks left, and it is the same number
always, since x₁/(x₂ − x₁) is d₂/(d₁ − d₂) when x is a size over d. The tape needs a length. The camera needs no size,
distance or speed. Under the train a toy, a third as large, a third as far off and a third as fast, gives the same looks
and comes at the same tick; its tape is a third as long. So the looks tell when and not which.

**What is taken away, first.** One of the looks. From one look nothing is told of when: a violet band says it could be
any tick. The tape's way goes on as it was.

**What is taken away, second.** The ratio, with the angle in its place. It is right far off and too long near by, the
more the larger the train looks; the last figure has it by size and distance. The paper's factor at the corner is π/2
for looks close together.

**What is taken away, third.** The steady going. A train that speeds up comes sooner than it is told. One that brakes,
and here it stops short, is told to come and does not, until it stands and two looks are the same. Both ways are wrong
here, and by the same amount: they are two ways to one answer and no check on each other.

**Every case at once.** Ten sizes by twenty-two distances, each told from its first two looks at the pace set. A press
takes it.

**What it does not show.** That a read tells when. It takes two looks, the earlier one kept, so it is an extent, in
ticks. That a tick is even, or how long it is: that is a clock's, carried in, and put in here. How large the train is,
or how far off: the toy says they are not told. It is known (Lee 1976), and no finding of ours.

**Checked.** In the page's own code, 20,000 trains taken at random, going steadily: by two looks right in all, the worst
off by less than 10⁻¹² of a tick; by one look none. The tape's answer and the looks' are the same in 30,000 of 30,000, a
third of them braking and a third speeding up. The toy's looks and its coming match the train's to rounding. By two
looks 220 of 220 cells are right at the page's first pace, by two angles 96. Mouse, touch, keys, every button, the run
to its end, reduced motion, light and dark, and windows of 320, 390, 700 and 920, with no errors. `npm test` was not
run, nor a real phone.

## 2. How deep is the pipe? (`buried-pipe.html`)

30 December. §6.4.3, one curve's width and height, and §6.4.4, whose curve it is. Both ways are in the textbooks of
gravity surveying (Blakely 1995).

**What it shows.** Weights hang on springs in a row over the ground. Over an empty pipe there is less ground to pull
them, and they hang higher. Two ways to how deep it is. By how they stand: a long pipe's pull square to the ground is
d/(x² + d²) of its mass, half its most just where x = d. So where the lift is half, the pipe is as far down as it is
along, and a line one down for one along from each side meets the other at the pipe. No weight, density or G is known,
and the depth comes in steps along the ground. By the amounts: how much the weights are lifted is 2Gλ/d, so with G, the
pipe's size and how heavy the ground is, d follows. The two are one number.

**What is taken away, first.** How heavy the ground is. Guessed at seven tenths of what it is, the second way gives
seven tenths of the depth. The first is as it was.

**What is taken away, second.** The pipe's being alone. A second as deep, with three tenths of its mass, moves both
ways. As far to the side as the pipe is down, the width is 20% too large, at one and a half times that 34%, at three
times 6%; the amounts' way is 13%, 9% and 3% too small. (The paper's 20%, 36% and 13% are of a rod's curve and a
constant fitted to the sum, where the page reads the half straight off, with the level far away known.) With the second
known and its curve taken out, both are right again.

**What is taken away, third.** Its being a pipe. A round tank's curve is at half its most at 0.77 of its depth and not
at its depth, so the rule reads it too shallow, and the amounts, taken for a pipe's, are far out. So the first way does
need something put in: the shape.

**Every case at once.** Twenty-one depths by eleven guesses at the ground, each told both ways: by the width right in
all, by the amounts in the one row where the guess is right. With a second pipe a few are right by the amounts, by luck.

**What it does not show.** That a read tells a depth: it takes many places along the ground, each kept, and the depth is
an extent, in steps. That the two agree is no evidence for either: both start from the inverse square. The springs' lift
is drawn far larger than it would be; on the paper's measured ground the first way came 16% high and 21% low (§6.4.4).
It is known, and no finding of ours.

**Checked.** In the page's own code, 5,000 pipes at random and 5,000 with the second taken out: both ways right in all,
to rounding. With a second pipe, right in about one in twenty-five. Mouse, touch, keys, buttons, light and dark, windows
of 320, 390, 700 and 920, with no errors. `npm test` was not run, nor a real phone.

## 3. A third glass (`third-glass.html`)

30 December. §8.1 and §8.4, Born's weight as a share, on the light of polarizers: Malus's law (1809).

**What it shows.** Dark glasses lie on a lit panel, each with lines that say which way it lets light through. Two with
their lines across each other let nothing by. Lay a third between them and light comes through, an eighth of the panel's
at most, with the third half way. Two ways to how much gets through each glass after the first. By the turn: measure it
with a protractor, and square its cosine. By how the lines stand: so much along the last glass's lines, a, and so much
across, b, and the share is a² over a² + b², which is 1/(1 + s²), with no angle. The two are one number at every glass,
and what gets through them all is the shares multiplied.

**What is taken away, first.** The third's being between. On top or underneath it never lets more through than there
was.

**What is taken away, second.** That light leaves a glass along its lines. Let each glass only sift, letting by what
comes within half a right angle of its lines and leaving it as it came. A glass more can then only stop more, and no
third lets light through, wherever it lies. Both ways go on giving the same number, and it is wrong, about one
setting in ten aside: they rest on the
same thing.

**Every case at once.** Twenty-four ways to lay the third by thirteen to lay the last, both told from the first, each as
bright as what gets through, a green dot where the third lets more through: 90 of 312 with it between, none with it on
top or underneath, none where light is only sifted.

**What it does not show.** Why light leaves a glass along its lines: that is put in. How one bit of light is let by or
not: it is of much light at once, and light that goes round (circular) is left out. That the two ways agree is no
evidence for either. The sifting rule is made up for the page. It is known, and no finding of ours.

**Checked.** In the page's own code the light is carried through the glasses by itself, with neither way used. 20,000
settings at random, 5,000 to each place of the third: both ways right in all, to rounding. Mouse, touch, keys, buttons,
the third turning, reduced motion, light and dark, windows of 320, 390, 700 and 920, with no errors. `npm test` was not
run, nor a real phone.

## 4. A ball in the middle (`middle-ball.html`)

30 December. §6.5, the best point: the energy one ball passes to another at rest, head on, is most when the two are
alike.

**What it shows.** A ball rolls at a small one and keeps most of what it has. Put a ball of a size between them in the
way, and more goes over: with a last ball a ninth of the first, 0.36 of the energy by itself, and 0.5625 with a middle
ball a third of the first. The best middle ball is as many times the one as the other is times it. Two ways to how much.
By the masses: weigh the balls, and at each hit work out the speeds from what is kept, mass by speed all told and energy
all told. By the ratio alone: set two balls as the parts a and b of one whole. In a square one whole wide, four pieces a
by b laid round the sides are what goes over, 4ab, and the hole in the middle, (a − b)², is what is kept. It closes when
the two are alike. No mass, unit or speed is asked, and the shares of the two hits are multiplied.

**What is taken away, first.** The middle ball, or its being of a size between. Much heavier than both, it passes on
less than none would.

**What is taken away, second.** One hit to a pair. A middle ball much lighter than both rattles between them, and the
last ball is hit more than once. The two shares multiplied are then far too small, and the way by the masses, which
follows every hit, stays right. So the short way has a condition of its own. At a middle ball no lighter than the
lighter of the two it always held.

**What is taken away, third.** That nothing is lost. Balls of clay stay together. Both ways are then wrong, and a middle
ball never helps.

**Every case at once.** Twenty-one sizes of middle ball by eleven of last, greener the more the last ends with, a dot
where the middle ball helps, a violet edge where the shares multiplied are wrong: of 231, it helps in 87 and the shares
are wrong in 74, 37 of them both. Of clay, it helps in none.

**What it does not show.** Two balls are two buckets and no relation space: that 4ab looks like a read's share is a
likeness of form only (§6.5, R1692). That the balls are springy, hit head on and do not spin or rub is put in. That the
two ways agree is no evidence for either, since both rest on the same two laws. The middle ball is known since Huygens
(*De motu corporum ex percussione*, 1703; cited from memory, not opened here), and is no finding of ours.

**Checked.** In the page's own code, 10,000 springy settings at random: mass by speed and energy kept to rounding; the
way by the masses right in all; the shares multiplied right in all 6,310 with a middle ball no lighter than the lighter
of the two, and in 557 of the other 3,690. The best middle ball by a search with every hit followed is the mean
proportional at each of 21 sizes of last ball, to the search's step. Mouse, touch, keys, buttons, the roll, reduced
motion, light and dark, windows of 320, 390, 700 and 920, with no errors. `npm test` was not run, nor a real phone.

## 5. Which card is wrong? (`bad-link.html`)

30 December. §7.3, loops of links (CHN, LTR).

**What it shows.** A few sticks, and to every two a card that says how many times as long the one is as the other. One
card is wrong. Two ways to which, both from the cards alone. In one unit: call a stick so many units long, give the
others the lengths that suit all the cards best, and look for the one card that, put right by itself, leaves every other
suited. By loops: take a stick round three cards and back, and see whether it comes back as long as it set out. The
wrong card is in every loop that fails and in none that closes. That way asks no unit and no length. With four sticks or
five each names the wrong card, however far wrong it is.

**What is taken away, first.** The fourth stick. With three there is one loop, and it says that a card is wrong and not
which. The lengths in one unit do no better.

**What is taken away, second.** That one card alone is wrong. Two that do not agree are mostly not told. Two at one
stick, wrong alike, agree with each other: with four sticks, both ways then name a good card, the third at that stick.
With a fifth stick they name none.

**What is taken away, third.** Anything to tell it by. Let all of one stick's cards be wrong alike. Every loop closes,
every card suits the lengths, and nothing shows that they are wrong, since the cards are just those of another stick.
Only the stick itself, or an amount carried in, would tell it. So loops that close do not show that the links are right.

**Every case at once.** Every card wrong alone and every two together, the second either way, with three sticks, four
and five: green where the wrong card is named, grey where it cannot be told, violet where a good card is named or
nothing seems wrong.

**What it does not show.** Every other card is exact, which is put in. Where each is a little off, no loop closes
exactly, and how near is near enough has to be declared. The wrong cards are all wrong by one factor, up or down. That
the two ways agree is no evidence for either: they are one sum done in two orders. Checking a survey by its loops is an
old practice, and no finding of ours.

**Checked.** In the page's own code, all 59,805 ways for the cards of three, four or five sticks to be right, too long
or too short: the two ways say the same in every one. One card wrong is named in all with four or five sticks and in
none with three. Two wrong, with four sticks: a good card is named in 24 of 60, and no card in the rest; with five, no
card in all 180. One card wrong by a factor at random from 1.1 to 2: named by both in 2,000 of 2,000. Mouse, touch,
keys, buttons, light and dark, windows of 320, 390, 700 and 920, with no errors. `npm test` was not run, nor a real
phone.

## 6. Which do you average? (`average-first.html`)

30 December. §7.2, parallaxes as measured: the transformation bias (Smith and Eichhorn 1996; Luri et al. 2018).

**What it shows.** A lighthouse straight out from one place on the shore, sighted again and again from another, one
stretch along. Each sighting slips a little on a board one stretch out, either way alike. How far in the line comes
there is a ratio, and the distance is one over it. Two ways to one distance from them all: take the average sighting and
turn it over once, or turn each over and take the average distance. Slips that are even on the board are not even out at
sea: a slip one way brings the crossing in a little, and the same slip the other way sends it far out, or past the end,
so that the line never meets. So the average distance is drawn off, and it has nothing to settle to, however many there
are. At small slips the far crossings are too rare to be met in a few hundred sightings, and it does no harm; from a
slip of about a third of the reading it shows.

**Where the two ways are one.** Take the middle one in place of the average. Turning over keeps the order, so the middle
sighting's distance is the middle distance, the same number. The lines that never meet have to be kept, and put in order
past the far end, since they are the far side of the row and not distances behind you.

**What is taken away, first.** The lines that never meet. Thrown out, the average of the distances comes out too far;
and where the slips are as large as the reading, the average sighting, and the middle one too, come out too near. They
looked like mistakes and were half of what balanced the rest.

**What is taken away, second.** That the slips fall alike to either side. With the sight a little off, every sighting is
over by the same, and both ways are wrong, by the average and by the middle, however many are taken. The average
distance is then sometimes right by one fault making up for the other.

**Every case at once.** What each way says as the sightings go on, from one to 3,001; and at every size of slip, from
none to as large as the reading, where the middle two thirds of a hundred goes come out.

**What it does not show.** That the middle is the better: with bell slips the average sighting comes a little closer.
That averaging distances is always wrong: with slips of a fifth of the reading or less both ways are within a tenth. The
green band is a tenth to either side, which is declared. The stretch of shore is an amount, or here a unit, that both
ways use alike. Known, and no finding of ours. The page opens on one set of sightings, picked as a middling one; *Sight
again* gives others.

**Checked.** In the page's own code, a thousand goes of 301 sightings each at 2.4 stretches. Within a tenth, by the
average sighting and by the average distance: at a slip of 0.2, 1,000 and 999; at 0.3, 1,000 and 188; at 0.5, 1,000 and
111; at 1, 919 and 56. By the middle one the two ways were the same in every go at every slip, and within a tenth in
1,000 at 0.3, 994 at 0.5 and 835 at 1. With the lines that never meet thrown out, at a slip of 1 neither average was
right in any go, the one 22% short and the other 2.3 times too far, by the middling go. With the sight off, the average
sighting was right in none at any slip. Mouse, touch, keys, buttons, light and dark, windows of 320, 390, 700 and 920,
with no errors. `npm test` was not run, nor a real phone.

## 7. How high does it bounce? (`how-high.html`)

30 December. §4.1, a bounce gives its size: A = gP²/8.

**What it shows.** Two balls, one a quarter of the other in every way: its size, and how high it bounces. Each has a
film of its own, taken from a quarter as far off for the small one, and in the films they look the same. Two ways to how
high each bounces. A tape held beside it. Or the ticks from bounce to bounce, counted: half of them are the fall, and a
thing falls so far in its first tick, three times that in the second, five, seven, and those laid end to end are the
height. It is the same height always. The small ball takes half the ticks, not a quarter.

**What each has to be given.** The tape has to be there, beside the ball. The ticks can be counted from a film, but how
far a thing falls in its first tick has to be carried in: that is the pull and the length of a tick, both amounts.

**What is taken away, first.** The right pull. On the Moon a thing falls a sixth as far in its first tick. Taken for the
Earth, both balls are told six times too high. With the Moon's pull carried in, the ticks tell it again.

**What is taken away, second.** The right tick. The small one's film slowed to half is the large one's, tick for tick,
and the ticks then say that it bounces four times as high as it does. This is how a model is filmed to look large.
Nothing in the film shows it.

**Every case at once.** How each looks as the ticks go, as a share of its own height, where the slowed film's curve lies
on the large one's; and every height from half a length to nine against its ticks, on the line that they are taken to
mean or off it.

**What it does not show.** That the looks tell a size: they are the same at every size, which is the point. That a read
tells it: the ticks are counted, a record, and the first tick's fall is an amount. A ball that loses nothing at the
ground, and no air, are put in, and the ticks are counted to a part of one. Galileo's law of fall, and no finding of
ours.

**Checked.** A ball stepped by a method of its own, with none of the page's formula, at 400 heights in the three places:
its ticks are the page's to within one part in 10,000. In the page's own code, at 2,000 heights taken at random the
ticks gave the tape's height every time on the Earth and on the Moon with its pull known; six times it on the Moon taken
for the Earth; and four times it for the small one's slowed film. The slowed film and the large one's were the same at
2,000 ticks of 2,000. Mouse, touch, keys, buttons, reduced motion, light and dark, windows of 320, 390, 700 and 920,
with no errors. `npm test` was not run, nor a real phone.
