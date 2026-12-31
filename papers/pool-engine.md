# The Pool Engine

*How a game of pool is worked out from how things stand to each other. First draft, 29 December 2026. A working paper:
the engine is `pool-engine.js`, and each number here is from a run named beside it, whose record is in `plans/`.*

## Abstract

The pool engine plays pool: a white struck by a cue, balls that slide, roll, spin, meet, bounce off cushions, jump and
drop. Its mechanics is classical. What is its own is how it is written. Every question it asks of two things is asked of
how they stand to each other, with no unit: two balls touch when their sizes, as shares of the distance between them,
add to 1. A direction is held as a pair of numbers and never as an angle. Every constant is a pure number, and the
engine has one size and one pull at its top, so a table four times as large plays the same game to the last digit. A
second engine, which keeps no place, size or speed at all but only how each two things stand and how that is changing,
plays the same game. Two simpler tables, made beside it, show what is lost when the play goes on from a finite number of
places, and how long a look at part of a table lasts (§12).

Against five measured shots the struck ball's speed is right to within 4%, and the white's to within 3% on four of the
five. Its cushion gives back less the harder it is met, in the way measured on a snooker table (§10).

## 1. What it is, and what it is not

The engine takes a table, the balls on it and a strike, and gives back everything that happens until the balls are at
rest: each contact, each cushion, each pot, and where each ball stands sixty times a second. The games page's pool games
and trick shots run on it.

It is a simulation by known laws. The push between balls is Newton's, with a part of the closing rate lost; the cloth is
Coriolis's (1835); the cushion is Han's (2005); the throw is Alciatore's fit; and playing from one event to the next is
the way of Alder and Wainwright (1959), used for pool by Leckie and Greenspan (2006) and by Kiefl's *pooltool* (2024). So no
number it gives is new, and none is evidence about anything but the engine.

What it is for, here, is to show that a whole working piece of physics can be written in relations, and to show just
where sizes, speeds and time have to be brought in.

**Words and letters.**

| Written | What it is |
| --- | --- |
| r, d | a ball's radius; the distance between two balls' middles |
| a, b | two shares, a + b = 1 where the two touch or make up a whole |
| R, G | the one length and the one pull at the engine's top: the pool ball's radius and gravity |
| e | how much of the closing rate comes back from a meeting, 0.96 between balls |
| n | the way from one middle to the other |
| slip | how fast a ball's lowest point goes over the cloth |
| z, w | how two things stand, and how that is changing, against one link (§9) |

A *relation* is how two things stand, which has no size. *Physical space* is where the sizes, the speeds and the time
are, and where all the working out is done. The terms are those of *Reads and Writes*, which this paper can be read
without.

## 2. When two balls touch

Take each ball's radius as a share of the distance between them:

a = r₁/d and b = r₂/d.

Far apart, a + b is less than 1. They touch when

**a + b = 1**,

and not before. The rule asks for no unit. It is the same for balls of any two sizes, and the same with a ball in the
air, where the distance takes in the height. It needs no root either: multiplied out it is (r₁ + r₂)² = d², and d² is a
sum of squares.

The ratio b/a is the ratio of the sizes, r₂/r₁. With one material that gives the masses too, as its cube. So from how
the two stand at the moment they touch the engine has when, which way, and how the push is to be divided.

A cushion's nose, the rounded post at a pocket's jaw and the pocket itself are met in the same way: a reach set against
a distance, and 1 where it is met.

**This is not a relation pair.** Two balls' sizes are two amounts, each had without the other. They meet at 1; they are
not two sides of one thing. The next section has one that is.

## 3. The push, and the cut

At a contact the part of the motion along n is turned back and the part across it is left alone (but for the grip,
below). Let z be the way from the first ball to the second and w how that is changing, both of any length. If z·w is
below nought they are closing, and each ball's motion changes along z itself, by

(1 + e)·(z·w)/(z·z)

times the other ball's share of the mass, and the second ball's the other way. The balls' way to each other never has to be made a length of 1.

**The cut shot is a relation pair.** Take two equal balls, nothing lost and no spin. The white comes in with a part of
its motion along n and a part across. Written as shares of its energy, a along and b across,

a + b = 1,

and these two are anchored: *across* has no meaning without *along*, and more of one is less of the other. The struck
ball leaves along n with a of the energy, the white across it with b, and so at a right angle, which players call the 90°
rule. A full hit is all a and the white stops dead. The thinnest graze is all b. In the middle, at the nexus, the energy
is shared evenly, at a cut of slope 1; a half-ball hit is short of it, ¾ and ¼.

**The shares can be seen on the cloth.** The cloth stops a ball that leaves without spin in a way as long as its energy, that is, as the
square of its speed. So with nothing lost the white's way is to the struck ball's as b to a, and at the nexus the two balls
stop as far from where they met. The engine gives it back, from b/a = 1/16 to 9, to a part in 10⁵. With its loss and its
grip put back the white goes a little less far:

| Across over along | b/a | The white's way over the struck ball's, nothing lost | As the engine has it |
| --- | --- | --- | --- |
| 0.577, a half-ball hit | 1/3 | 0.333 | 0.254 |
| 1, the nexus | 1 | 1.000 | 0.875 |
| 2 | 4 | 4.000 | 3.845 |

(Struck at a speed of √(R·G), on a table with no cushion in the way.) This is for a white that comes in without roll. One
that is already rolling runs on after the hit, and stops level with the other at a fuller one, near b = 0.3. That is the
roll's doing: the hit is shared as before, but the way no longer tells the share. The mechanics is textbook; the reading is ours.

Each contact in the engine keeps its two shares, as a readout that no push uses. With a post, or balls of two weights, they
are the shares of the energy the two close with, and what each ball leaves with is another matter. One of the challenges
asks for the nexus: an even hit, and both balls stopped as far.

So the same equation is met twice in one collision, and says two things. For the sizes it says *when*. For the cut it
says *how it is shared*, and only the second is a relation pair.

**The grip between balls.** Polished balls still catch a little as they slide over each other. The engine takes the
slide where they touch, from both motions and both spins, and pulls against it by a share of the push, 0.00995 +
0.108·e^(−1.088·v), v the sliding speed in metres a second (Alciatore's fit), or by as much as stops the slide if that is
less. This throws a struck ball a few degrees off its line, and hands it some of the white's spin.

## 4. The cloth: sliding, and rolling

A ball's lowest point goes over the cloth at its slip: how the ball goes, together with how fast its face turns there.
While there is a slip the cloth pulls against it with the same strength, whatever the slip's size.

The pull slows or speeds the ball's going and turns it at once, and always in the same parts: 2/7 of the slip is made up by the
going and 5/7 by the turning. When the slip is gone the ball rolls, the going and the turning level, 1 to 1. From there
only the cloth's small drag slows it, and the two stay level until it stops.

Two things follow, and both hold in the engine to 3·10⁻¹⁶ over 743 slides (RLE run 2):

- the slip only shrinks, and always along its own line. So a sliding ball's path is a parabola, or a straight line, until it rolls, and that is
  all there is to draw, follow and massé;
- the motion less 2/7 of the slip is kept. That is how the ball will go when it rolls, and it is settled when the slide
  begins.

The energy falls into the same two: 7/10 of the square of what is kept and 1/7 of the square of the slip, for a ball of
mass 1. The cloth takes the second and leaves the first.

**Going and turning are not a relation pair** (argued). A ball can go with no turning, or turn where it stands. The cloth
trades one for the other along a straight line, and not by a turn. They are two amounts, and rolling is where they are
level.

Spin about the upright, *side*, has no part in the slip. It wears off by itself, and matters only at a cushion or
another ball.

## 5. The strike and the cushion

**The strike.** The cue meets the white at a point of its face, given as two shares of its half-width, across and up.
While the chalk holds, the push goes along the cue, and what is off the middle becomes spin. Struck 2/5 of the way up, the
white rolls at once. Past the chalk's grip (0.6) the tip slides and the shot is a miscue. Struck to a side, the white leaves
a little off the cue's line, by the slope

(5/2)·b·√(1 − b²) / (1 + m + (5/2)·(1 − b²)),

b the share across and m how many times the cue's end the ball weighs, here 20 (Alciatore).

**The cushion.** A cushion's nose is above the ball's middle, by 0.27 of its radius, so it pushes the ball down as well as
back. Han's model takes that height as a share, and works out one push with a part given back and a friction (0.2) that
either stops the slide at the nose or does not. The part given back is 0.85 for a slow ball, and less for a fast one,

0.85/(1 + 0.00505·w²/(G·R)),

w the speed straight into the cushion. That fall is added to Han's (§10). With it left out the engine's push agrees with
*pooltool*'s to 10⁻¹⁵ over 200 states (PEX run 1). A ball's radius and its spin only ever come in together, as how fast its face goes.

## 6. No angles

A direction in the engine is a pair of numbers, along and across, from the strike until the last ball stops. An angle comes
in only where a person writes one, and is turned to a pair there, once. A whole shot then calls for no sine, cosine or
arctangent (PSV). Two directions are put together, and one is taken from another, by adding and multiplying.

This does not change the game. Before, each shot made about 13 such calls; without them 14 of the 15 reference shots come
out alike to 3·10⁻¹⁵ of a table, and the break, with its 78 contacts, to 7·10⁻¹¹. What it shows is that no question a
collision asks is about an angle.

A few square roots are left: where a direction is made a length of 1, how fast a thing goes, and when a thing happens.

## 7. One size at the top

The engine is given two amounts, R and G. All else is a pure number: the table is so many R long, a tick is a part of
√(R/G), the cloth's grip is 0.195 of G. So nothing in it can tell how large the table is.

This can be tried. Make R four times as large and leave G; lengths go up 4 times, and speeds and times 2. On 35 shots, the
fifteen reference shots and twenty breaks, the same game is played, bit for bit. With one number alone left in its old
unit, the length of a tick, not one of the 35 is (PEX run 1).

This is the old rule that a law of physics keeps its form when the units are changed (Buckingham 1914). It does not say
that a real table four times as large would play alike. Cloth and cushions are made of stuff, which has sizes of its
own.

## 8. When

Which way and how much are asked of two things at a time. *When* is not: the next thing to happen is the first over the
whole table. This is where a clock comes in, and the engine has had two.

**By steps.** At first every ball was moved a little, the same small time for all, and then each two were asked whether
they had met. A meeting is then always found late, and what is found hangs on the size of the step.

**By events.** Between one thing happening and the next, each ball's path on the cloth is known whole: a parabola while it
slides, a line while it rolls. So the engine works out when each thing would happen and goes straight to the first. Two
balls meet at a root of a quartic, which is a + b = 1 again with the time in it. As the steps are made smaller the old way
comes to this one (EVT, PEB), and it has been the engine's way since December 2026.

**In the air** a ball goes straight along the table and falls at G. Its landing is a root of a quadratic, and its meeting
another ball is a quartic still, with the height in the distance. A cushion meets it only while its foot is no higher than the
nose, and a pocket takes it only when it is low, so its coming down past either height is an event as well.

How much the clock matters shows here, since the air was the last thing left to the steps. Over 62 shots with the cue raised,
4 steps a frame gave the order of events that very small steps lead to on only 19, and 1024 steps on 60. One of the engine's
own reference shots, a massé, potted its ball at 4 steps and at 8, and not at 16 or 4096 (RLE run 3). It went in by the size of
the step.

Balls that touch at one moment are met all at once, by a rule of Smith and others (2012): the pushes that together stop them,
none pulling, then a part of as much again. Taken one after another, as they were until 29 December 2026, the order the balls
were listed in told which of a tight rack went in; now no listing does (TBT runs 1 to 3).

A ball can also lean on another: with follow, it comes back to the ball it struck in hops that never quite end. A meeting slower
than a set small speed gives nothing back, and the two stay together, with a steady push that keeps them from closing until
they part of themselves (Moreau; Baraff 1994). A cushion is a contact of the same kind, one that does not move. Such a path is no curve of the simple kind, so while two balls are held the shot
goes by pieces of 0.02 of √(R/G). That is a step put in, and it can be seen: with pieces half as long, a ball squeezed on a cushion by others ends up to 0.07 R elsewhere (TBT run 4).

**On a slope.** The pull of a slope is steady, and the cloth's drag has one size and points against the motion, so a rolling ball
bends as it slows. Let q be its speed as a pair, A the pull along the table and K the drag. Then K|q| + A·q falls at the steady
rate K² − |A|², so the moment it stops is known, and the moment a slip ends in the same way, when the drag is the larger; when it
is not, a ball need never stop. The law is the classical one of a skier on a slope. The way between is an exact form in powers, but where
two such ways touch is the root of no polynomial. So the ball goes by pieces of steady pull, short enough that none leaves its
way by much more than a millionth of R (TLT runs 1 and 2). A level table asks none of this and plays bit for bit as before.

A heap let onto a slope runs down to the low cushion and rests there. Two rules are put in for that. A ball gripped at several places at once has
its grips eased when they turn it back and forth, and a heap none of whose balls has gone a fiftieth of R in about a second is at rest.
A large heap is still slow to work out: a tenth to a half of a second as a rule, and 1.4 seconds at worst in 80 (FHP).

**A post.** A ball that nothing moves is a ball whose share of every push and every rub is nothing: the other ball's mass over its own
is 0. The laws are the same, and a post is met at its moment like any ball (FXB run 1).

**A cup.** A pocket takes a ball at any speed; a golf cup does not. A ball whose centre comes over a cup begins to fall. If it is still over it when it has fallen its own radius, √(2r/G) later, it
drops; if it leaves first, it meets the far rim, which takes part of its going outward and none of its going round. Coming over, falling far enough and leaving are three more moments, each a root, and nothing has to be
foretold (CUP run 1; the simplest form of Holmes 1991).

Steps are still used for crowds of more than 40 balls, and for a few games' own rules.

## 9. An engine that keeps relations only

All this asks its questions in relations, and still keeps the answers as places: each ball's x and z on the table, and
its speed. The second engine (`runs/rle/relations.mjs`) keeps none.

**What it keeps.** Take one link, from one mark of the table to another. For every two things keep

- z, how they stand, against the link (a pair of numbers), and
- w, how that is changing, against how fast the white was struck.

For each ball keep its size against the link, how fast its face turns against the same rate, and, for a ball off the
cloth, its height and how fast it rises. For the whole keep one number, N, the cloth's pull against the going: G times
the link over the square of the white's speed.

**What is gone.** Where the table is, which way it is turned, how large it all is, whether the whole is moving along,
and how fast it is all going. These are not hidden or set to nought. They are nowhere in the state. Moved, turned, made
larger, sent along and speeded up, a scene gives the same state to 2·10⁻¹⁴, and the same shot.

**What it plays.** The pool engine's own game, with its cloth, spin, grip, cushions and pockets.

| Set beside `pool-engine.js` | Alike |
| --- | --- |
| 13 reference shots that stay on the cloth | 12, to 10⁻¹³ of the table; the break parts |
| 60 made shots of 7 balls | 60, to 3·10⁻¹² |
| 302 shots with a ball in the air | 301, to 2·10⁻¹¹; in the other a ball leans on another |
| 1,400 breaks, both with the rules of §8 for balls touching together | 1,400, to 10⁻³ R, the middle one to 6·10⁻¹³ R |
| 540 made shots that press balls against a cushion | 540, to 10⁻⁷ R |

The break parts because it doubles any error many times over: moved by 10⁻¹⁵ of a table the pool engine parts from itself
as well. The 60 were 59 when first run. The one that parted led to a slip in the pool engine, whose pocket edges were given
as directions not quite of length 1, and which has been put right (RLE run 2). The 540 were 531. The other 9 led to another:
a pair that meets was still slid back to where it had touched, as if found late, when by events it is found on time. The
slide is some billionths of a radius. It was enough to part one moment into two, and the meetings were then taken one after
another. It has been taken out (TBT run 4).

**What it does not gain.** It is no more exact: over a long run of contacts the two ways of keeping lose the order at the
same place (RLE run 1). And with a table there, every ball is told against the table, so those relations alone would do,
and the ones between balls follow. That is the list of places again, with the units divided out. So the two engines differ
in what is left out, and in nothing they foretell.

**What it cannot leave out.** Take the table away. Two scenes can have every distance alike, and every distance changing
alike, and still go on differently, when one of them is turning as a whole. How fast the whole is turning has to be put
in. This is Newton's bucket (1687), and that the start needs just this much more than the distances is Poincaré's remark
(1902); theories that do without it are Barbour and Bertotti's (1982). With a table it is put in by taking the table not
to turn.

**Who came before.** The idea is old. Lagrange (1772) described three bodies by the distances between them, which leaves out
where the whole is and which way it is turned; Albouy and Chenciner (1998) did it for any number. Heggie (1974) kept a
vector for every pair, each as if it were free, to compute the motion of a few stars. Barbour (2003) left out the size as
well. It has been run on a computer too, for three points: Anderson (2008) solved for a triangle's shape alone, and Rose and
Dullin (2013) compute three bodies from the sides of their triangle, the size kept and the whole not turning.

In all of these the things are points that pull on each other. Here they have sizes and touch, at a + b = 1, and spin, slide
and bounce, and the whole may turn. No earlier engine that keeps only relations for things that touch was found. The search
was not deep, and web searches are poor at finding code with no paper (`plans/rle-search.md`). So what may be new is how this
one is put together, and not the idea.

**What is physical space's.** The relations are the state. Going on from one moment to the next, finding which event is
first, and all the working out are done in physical space. The relation space does none of it.

## 10. How it stands to measurement

Mathavan, Jackson and Parkin (2014) filmed five snooker shots, a rolling white into a ball at rest. With no constant of
the engine changed (MPD run 1):

| Shot | Struck ball's speed | White's speed | White's direction |
| ---: | ---: | ---: | ---: |
| 1 | +3.8% | +11.6% | −3.0° |
| 2 | −2.5% | −3.0% | +1.0° |
| 3 | +0.2% | −1.5% | +0.4° |
| 4 | +3.6% | +0.4% | +0.1° |
| 5 | +1.3% | −0.2% | +1.8° |

The bounds, written beforehand, were 5%, 10% and 3°. The first held on all five. The other two were broken by shot 1, where
the authors' own model misses by about as much and the same way. Why is not known.

**The cushion.** Han's model gives back the same part of the speed at any speed, and a real cushion does not. A snooker
cushion was measured from 0.28 to 3.5 metres a second (Mathavan and others 2009): of a rolling ball's speed it gives back
0.95 near 1 metre a second and 0.80 at 3.5. The engine now follows the shape of that (CSP):

| Speed, m/s | Han's alone | The engine | Snooker, measured |
| ---: | ---: | ---: | ---: |
| 1 | 0.81 | 0.80 | 0.95 |
| 2 | 0.81 | 0.76 | 0.91 |
| 3 | 0.81 | 0.69 | 0.84 |
| 3.5 | 0.81 | 0.66 | 0.80 |

Each told against its own value at 1 metre a second, the last two columns part by 0.011 at most. One number was fitted for this,
so it is a fit and not a test. The level was left as it was, lower than the snooker cushion's, because the engine is of a pool
table. The one measurement of a pool rail found that could be read, a forum post, has a ball at 1.4 metres a second keep 0.52 of its
speed on a cold day and 0.55 on a warm one, once it rolls again; the engine gives 0.53. No measurement of a pool cushion at
several speeds was found, and none of either kind above 3.5 metres a second.

The throw is Alciatore's fit to his own measurements, so agreement with those would say nothing.

## 11. Put to use: an aim, and a place for the white

(The counts here were made before the cushion gave back less at speed, §10.)

Two ideas of the series were given work a player does. Both are engine work: they show what the ideas can do here, and are no
evidence about the world.

**An aim, by the write.** The aim wanted is a place on the ways round the white, and a shot flown tells only which side of it
the shot was on. The write of *Reads and Writes* closes in on it: steps outward till the side changes, home to the middle of
the place kept, the next places no wider than that step. Searching so is classical (Bentley and Yao 1976). By the rule set
beforehand it failed on its own. It finds the way through the middle of the pocket's mouth, and that way does not always pot:
a jaw turns the ball away, it falls short, or the white goes in too. Pots in 100, on a table with nothing in the way:

| Shots | The first guess | Looking to either side, 3 and 16 flights | The write alone, 3 and 16 | The write, then looking about its home, 3 and 16 |
| --- | --- | --- | --- | --- |
| Straight to a pocket | 88 | 93, 98 | 88, 87 | 98, 99 |
| Off one cushion | 8 | 13, 35 | 33, 35 | 33, 42 |
| Off another ball | 74 | 82, 88 | 78, 80 | 85, 92 |

So it is worth most where the guess is far off, as off a cushion, and best with a look about where it ends. (There were 48
shots off a cushion, so those figures are good to about 7 in 100; the last column was added after a trial, before the run.)

**A place for the white, by the share.** A pot fixes the cut, and so the share (§3). The power and the height of the strike
are left. From the share, the roll the white brings and the cloth in closed form, where it stops is told with no flight, so
the power and height for a wanted place can be guessed at once, and the guess mended by what each flight missed by. The
mechanics is classical; players call it position play. Stopped within a ball's width of the place, in 100:

| Cushions the white meets | By the share, 2 and 16 flights | By searching, 2 and 16 | By the share, then searching about it, 16 |
| --- | --- | --- | --- |
| None | 81, 87 | 37, 84 | 98 |
| One | 38, 66 | 23, 83 | 87 |
| Two or more | 13, 27 | 3, 65 | 62 |

With no cushion, two flights do nearly what a search does in sixteen. With the share always called even they do 11, so it is
the share that does it. A cushion takes most of that away: one number stands there for a good deal of the cushion's working.

**In play neither made the computer players better.** In bank pool the write by itself landed as many banks as
before, 60 in 100 against 59, a table having many banks to choose from; what helped was to fly each good shot again as the
hand might slip. In nine-ball six shots chosen by the share, flown beside the twelve set ones, left the next ball 3 to 5 in
100 better, about what six more set shots did, and won 2,207 games to 2,171, which is no gain. A player that can fly a dozen
shots ahead is little helped by a better first guess. Where one shot is given and the flights are few, the
share helps with no cushion met, and the write with a look about its home.

**It helps a person.** Trick shots and six pool games in the games repo now ask the player where the white is to stop. The aim
is the player's and stays. The share weighs 480 powers and heights with no flight, the nearest is flown and mended by its
miss up to four times, and then the best is searched about, 60 flights at most. In a pool game what a strike is worth is
asked of the game's own rules, run on a copy: one that loses the game is never taken, one that keeps the turn is
preferred. Each place was the end of a shot drawn by chance, so the white could be sent there:

| Tables | Places | Within one ball's width | Within two |
| --- | --- | --- | --- |
| Made up, one to four balls to hit | 159 | 141 | 156 |
| The same, no cushion or second ball met | 30 | 29 | 30 |
| Six pool games, part way through | 240 | 218 | 234 |

Of 194 places drawn anywhere on the made-up tables, many of them out of reach for that aim, it came within one width of 106 and two of 144.
It took about 38 flights a place and less than a tenth of a second on the machine it was measured on. In the pool games the strike found kept the turn 106 times
of 240, where the chance shots that gave the places kept it 69. This is the finder's own count, in the engine's own flights, and
the games play the strike it finds exactly.

**With a hand that slips** by 0.4° in the aim, 5% in the power and a twentieth of the radius in the height, all put in and not
measured on people, the white stops within one width 48 times in 100 on the made-up tables and within two 67, and in the pool
games 64 and 80. With nothing met after the first ball two widths are kept 90 times in 100, after two cushions or more 51, after
another ball 41. The slip in the aim does the most harm, and that is the part the player chose. Other strikes that reach the same
places are spoilt about as much. Whether the aid helps a person win was not measured.

## 12. Places in the play, and a look at part of a table

The engine runs on without a break, and what is told of a table comes in a finite number of places. Two made tables were run
to see what that costs, and one was drawn. The balls are equal discs that lose nothing, with no cloth and no spin, so these
tables are simpler than the engine's, and each has a small program of its own. What they show follows from laws put in
by us, and is no evidence about the world.

**Going on from the place, or keeping a record beside.** At a contact, how the two balls stand is one of 2K places, K to
each side of a full hit (PRW). Either the balls run on as they were and the place is only written down, or they part as if
struck at the middle of the kept place.

Beside the running table the record never runs dry. A ball among fixed ones brings 1.54 bits a contact at K = 2 and 1.59
at K = 4 and 8. The bits come from the balls being round, which makes a small difference in where they meet about three
times as large at each contact (Sinai 1970): measured with no record, that growth is itself 1.593 bits. That the two
agree is known (Pesin 1977). So a larger K brings hardly any more.

With the balls going on from the kept place, the growth is gone. Every strike within one place turns a ball by the same
amount, so two like starts are drawn together. The whole record then holds 5.2 bits at K = 2 and 9.2 at K = 4, and
stops. Momentum and energy balance exactly all the same, and the play runs backward exactly. By this rule a table can
have the growth, or go on from its places, and not both. Two things foretold were wrong: paths took longer to close into
a round than was said, and forty balls together, expected to stop closing up, did not.

**A look at part of a large table.** Ten thousand balls run on in full, and nothing about a look touches them. A look is
taken once and run on by itself by the same laws. The question is how long it has half of its balls to within half a
ball's width (VPT; time is in ball widths at the balls' usual speed).

Two things end it. One is what comes in from outside, which the look never had. A square view 20 across is its own for
3.7, one 80 across for 8.9, and no finer look makes that longer. The other is the width of the places: each doubling of
K adds a steady 0.4 or so, until the first takes over. So a view with edges has a finite K that is as good, to any set
error, as a look with no places at all. That such a time has an end however fine the look was argued for the weather by
Lorenz (1969).

**The look laid by the Cauchy** has no edge. K places share a half turn evenly, and place k lies at

x = P·tan(kπ/K)

from the focus, so they are finest there and the last ones reach as far as the table does. P is the *thumb*: half the
places lie within P of the focus. With the same places at the focus as a view 20 across, and asked about the ten in the
middle:

| K, each way | The view with edges | Laid by the Cauchy |
| --- | --- | --- |
| 2⁸ | 3.07 | 2.79 |
| 2¹² | 4.54 | 4.75 |
| 2¹⁶ | 5.33 | 6.34 |
| 2²⁰ | 5.45 | 8.17 |
| 2²⁶ | 5.45 | 10.80 |

The view with edges stops at 5.45 and the other goes on, by about 0.4 a doubling. It was foretold to do no worse at any
K, and that failed: with few places it is 9% behind, since some of them are spent far away. Against places of one width
over the whole table, which have no edge either, it gives the same time with an eighth to a quarter of the places. Of
the thumbs tried, half a ball to 64 balls, the best was 4 balls at both K tried, and any from 2 to 16 did nearly as
well. That may go with having asked about the middle ten.

**How many places it takes to show no seam.** Lay the places as square boxes on a screen, each holding the next piece of
the table at one scale, a bar of them across and a bar down, with a K for each. Boxes of width b touch at the focus when
P = b/tan(π/K), and open out from it. The space between two of them at x is about b·(x/P)²: the table is not stretched,
and all of the unevenness is in the spaces. A seam is seen only where a space is as wide as a pixel, g. So for none to
show in a view reaching h each side of the focus, it is enough that the last one is under g:

**K = π/atan(√(b·g)/h)**.

Only how h and g stand to b counts, so the rule has no unit, and nothing past the view comes into it. With 48-pixel
boxes on a view 1,028 by 514 pixels it gives 234 across and 117 down, and the last space comes to 0.96 of a pixel.
Counted on the drawn page, at six sizes of box and four kinds of screen, no seam was found. A view twice as wide asks for about twice the K, and boxes four times as large
for about half. A larger K does not end the unevenness. It moves it out past the edge
of the view. The rule is short geometry and is not offered as new.

That is a K for the eye, and the one before it is a K for how long a look lasts. They answer different questions, and
neither is a K the table has.

## 13. What is put in

- **Laws:** Newton's push with a part lost; a cloth whose grip does not hang on the slip's speed; Han's cushion;
  Alciatore's grip and squirt.
- **Pure numbers:** between balls 0.96 given back; at a cushion 0.85 given back, 0.00505 for how it falls with speed, and 0.2 of friction; the cloth's grip
  0.195 of G and its drag 0.0078; the chalk 0.6; the slate gives back half.
- **Amounts:** R and G at the top, and how hard the white is struck.
- **Taken as so:** balls perfectly round and of one stuff; contacts that take no time; a table that does not turn; no air;
  contacts at the same moment shared out by one rule, not by how the balls give; no grip between balls when one is in the air.

## 14. What is open

- Whether the best thumb goes with how much is asked about, how the looks of §12 fare on the engine's own table, with cloth, spin and loss, and a look taken by one of the balls.
- A heap leaning on a slope. Its grips drag where they should hold, so the last of its creep is stopped by a rule (§8) and not by
  the contacts themselves.
- A pool cushion measured at several speeds. How the engine's falls off is a snooker cushion's, and the number for it is told
  against √(R·G), where a cushion's own stuff would have a say in a real one.
- How three balls touching at once share a push. The engine has a rule for it that asks no order, but springs of two kinds
  part from it and from each other (TBT run 1): how the balls give would have to be put in.
- A deeper search for engines that keep only relations, above all for code with no paper (§9).

## Where it is kept

`pool-engine.js` is the source; the games page carries it word for word. The runs: ENG, PEX, EVT, PEB, PSV, MPD and RLE,
each `plans/<code>-plan.md` and `runs/<code>/`. §11's are `plans/aim-write.md`, `plans/place-white.md` and
`plans/place-hand.md`. §12's are PRW and VPT, and its table is drawn on `big-table.html`. The games' own trials and the
player's aid are in the games repo's `docs/tables.md`. *Reads and Writes* §14 has the engine's place in that paper.

## References

Sinai, Pesin and Lorenz were checked against their catalogue entries and abstracts and not opened. The two papers of
Mathavan and others were read for MPD. Anderson, and Rose and Dullin, were opened in part. None of the rest was opened
for this draft: what §9 says of Lagrange, Albouy and Chenciner, Heggie and Barbour is from papers that cite them.

- Albouy, A. and Chenciner, A. (1998). Le problème des n corps et les distances mutuelles. *Inventiones Mathematicae* 131,
  151–184.
- Alciatore, D. G. Technical proofs TP A.14 (throw) and TP A.31 (squirt). *Billiards and Pool Principles, Techniques, and
  Resources*, Colorado State University.
- Alder, B. J. and Wainwright, T. E. (1959). Studies in molecular dynamics. I. General method. *Journal of Chemical
  Physics* 31, 459–466.
- Anderson, E. (2008). Triangleland. I. Classical dynamics with exchange of relative angular momentum. arXiv:0809.1168.
- Barbour, J. (2003). Scale-invariant gravity: particle dynamics. *Classical and Quantum Gravity* 20, 1543.
- Barbour, J. B. and Bertotti, B. (1982). Mach's principle and the structure of dynamical theories. *Proceedings of the
  Royal Society of London A* 382, 295–306.
- Bentley, J. L. and Yao, A. C.-C. (1976). An almost optimal algorithm for unbounded searching. *Information Processing
  Letters* 5(3), 82–87. Not opened.
- Buckingham, E. (1914). On physically similar systems; illustrations of the use of dimensional equations. *Physical
  Review* 4, 345–376.
- Coriolis, G. (1835). *Théorie mathématique des effets du jeu de billard.* Carilian-Goeury, Paris.
- Baraff, D. (1994). Fast contact force computation for nonpenetrating rigid bodies. *SIGGRAPH 94*, 23–34. Not opened.
- Han, I. (2005). Dynamics in carom and three cushion billiards. *Journal of Mechanical Science and Technology* 19(4),
  976–984.
- Heggie, D. C. (1974). A global regularisation of the gravitational N-body problem. *Celestial Mechanics* 10, 217–241.
- Kiefl, E. (2024). Pooltool: a Python package for realistic billiards simulation. *Journal of Open Source Software*
  9(101), 7301.
- Lagrange, J.-L. (1772). *Essai sur le problème des trois corps.*
- Leckie, W. and Greenspan, M. (2006). An event-based pool physics simulator. *Advances in Computer Games*, Lecture Notes
  in Computer Science 4250, 247–262.
- Lorenz, E. N. (1969). The predictability of a flow which possesses many scales of motion. *Tellus* 21(3), 289–307.
- Mathavan, S., Jackson, M. R. and Parkin, R. M. (2009). Application of high-speed imaging to determine the dynamics of
  billiards. *American Journal of Physics* 77(9), 788–794.
- Mathavan, S., Jackson, M. R. and Parkin, R. M. (2014). Numerical simulations of the frictional collisions of solid balls
  on a rough surface. *Sports Engineering*. doi:10.1007/s12283-014-0158-y.
- Newton, I. (1687). *Philosophiæ Naturalis Principia Mathematica.* London.
- Pesin, Ya. B. (1977). Characteristic Lyapunov exponents and smooth ergodic theory. *Russian Mathematical Surveys* 32(4), 55–114.
- Poincaré, H. (1902). *La Science et l'hypothèse.* Flammarion, Paris.
- Rose, D. and Dullin, H. R. (2013). A symplectic integrator for the symmetry reduced and regularised planar 3-body problem
  with vanishing angular momentum. arXiv:1302.0912.
- Sinai, Ya. G. (1970). Dynamical systems with elastic reflections. Ergodic properties of dispersing billiards. *Russian Mathematical
  Surveys* 25(2), 137–189.
- Smith, B., Kaufman, D. M., Vouga, E., Tamstorf, R. and Grinspun, E. (2012). Reflections on simultaneous impact. *ACM
  Transactions on Graphics* 31(4), 106. Opened in part.
