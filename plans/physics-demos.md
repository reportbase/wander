# The physics paper's results, shown

30 December 2026. Tom: "physics paper needs demos". The paper is *Reads and Writes in Physics*,
`papers/reads-and-writes-physics.md`; the demos of *Reads and Writes* itself are in `plans/claim-demos.md`, whose
opening says what makes a good one, and it holds here: a thing everyone knows, something of the visitor's put in, right
or wrong at a glance, one button that takes away one thing it rests on, and a figure with every case at once. No text on
a page but its title, controls and figures, and a link to the physics paper.

The paper takes known physics and sorts it: what one standpoint can read, and what needs an amount carried in. So a demo
here should show the sort and not only the physics: that the answer is had from looks alone, and which looks, or that it
is not and what has to be brought. It is known physics and is said to be. A demo is never evidence: the paper's evidence
is its runs.

The list, in the paper's order. It is not all of the paper: §9's slots on measured data and §11's failures have not been
gone through.

| The result | What shows it | Does it break when a part is taken away? |
| --- | --- | --- |
| Two looks a tick apart tell when a coming thing arrives, with nothing else known (§4.1) | `two-looks.html`; `approach.html`, walked | yes: one look; two angles; a train that brakes or speeds up |
| A bounce's ticks, counted, tell its size, and its looks do not (§4.1) | none yet | to make: a model filmed and the real thing filmed |
| A moving sky crowds ahead, and the speed is had from directions alone (§5.1) | `boost-sky.html` | not looked at |
| Two boosts joined leave a turn (§5.3) | `plane-sphere.html`, `euler.html`, in passing | none |
| A lamp's light falls as the square because it covers fewer directions, each as bright as before (§6.1, §6.2) | `thin.html`, `pinhole.html`, `thumb-sphere.html` | not looked at |
| Counts by brightness need no distance (§6.3) | `sky.html` | not looked at |
| A buried thing's depth is had from how wide its pull's curve is, with no mass known, until something else lies near (§6.4.4) | none yet | to make: a second pipe beside the first |
| The most is passed on when the two are equal: a ball to a ball, a source to its load (§6.5) | none yet | to make: a middle ball put between two unlike ones |
| How far off a thing is, from two standpoints (§7.1) | `tree-sights.html`, `head-turn.html`, `parallax.html` | yes, on `tree-sights.html`: the same spot twice; the paces not counted |
| Turning measured parallaxes over into distances and averaging them goes wrong (§7.2) | `parallax.html`, in part | to make |
| A loop of links that does not close says one is wrong, and loops that share links say which (§7.3) | `ladder.html` has the rungs and not the loops | to make: two links wrong at once |
| What gets through two polarizers is a share told by how they stand, and a third put between lets light through again (§8.1, §8.4) | `many-rings.html`, for a spin | to make: light as a stream that is only thinned |
| A direction carried round a loop comes back turned by the area gone round (§5.4, §8.5) | `arrow-round.html` | yes: set by a compass |
| Two balls touch when their two radii, each over the distance, add to 1, and a small fault in the aim grows at each hit (§10.1) | `pool.html`, `pool-infinite.html`, `moon.html` | to make, for the aim |
| Where the two vantages part (§13) | none yet | to be read for a case that can be shown |

## 1. When will it get here? (`two-looks.html`)

30 December. §4.1, time to contact is the reading over its rate (Lee 1976).

**What it shows.** A train comes at a camera on a straight track. At each tick the camera keeps how large the train
looks and nothing else. How large it looked, cut into pieces of how much it has grown since, is as many ticks as are
left. Neither its size, its distance nor its speed is known. Under it a toy, a third as large, a third as far off and a
third as fast, gives the same looks and comes at the same tick, so the looks tell when and not which.

**What is taken away, first.** One of the looks. From one look nothing is told of when: a violet band says it could be
any tick.

**What is taken away, second.** The ratio, with the angle in its place. It is right far off and too long near by, the
more the larger the train looks; the last figure has it by size and distance. The paper's factor at the corner is π/2
for looks close together.

**What is taken away, third.** The steady going. A train that speeds up comes sooner than it is told. One that brakes,
and here it stops short, is told to come and does not, until it stands and two looks are the same.

**Every case at once.** Ten sizes by twenty-two distances, each told from its first two looks at the pace set. A press
takes it.

**What it does not show.** That a read tells when. It takes two looks, the earlier one kept, so it is an extent, in
ticks. That a tick is even, or how long it is: that is a clock's, carried in, and put in here. How large the train is,
or how far off: the toy says they are not told. It is known (Lee 1976), and no finding of ours.

**Checked.** In the page's own code, 20,000 trains taken at random, going steadily: by two looks right in all, the worst
off by less than 10⁻¹² of a tick; by one look none. The toy's looks and its coming match the train's to rounding. By two
looks 220 of 220 cells are right at the page's first pace, by two angles 96. Mouse, touch, keys, every button, the run
to its end, reduced motion, light and dark, and windows of 320, 390, 700 and 920, with no errors. `npm test` was not
run, nor a real phone.
