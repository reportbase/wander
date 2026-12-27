# How much a leaning read misses in all

*Claude, 27 December 2026. Tom, asked whether to work out how much a leaning read misses in all: "yes, work out how
much a leaning read misses". Kind: exact for the read by itself, the cycle a computation on streams made for it. No
data and no new number of the series' own (R1698). `runs/lean-loss/check.py`, about twenty seconds. It goes on from
`plans/leaning-k.md`, where a lean of one law keeps the loss's share times its own, and `plans/lean-turned.md`
(R1912).*

## The question

The quantization loss, 1 − sinc²(π/2K), is the least a read of K places misses (R1848, R1851). An answer that leans
misses more. How much more, where K comes from home's last step?

**What would have gone against it.** A lean whose part hangs on where home is, so that the two parts cannot be told
apart.

## The read by itself (exact)

Let the thing be as likely anywhere, the lean alike at every place and to either side, and the place j over from the
right one kept with the chance f(j). Then a read of K places keeps

> sinc²(π/2K) times the square of the mean of cos(jπ/K) over the lean.

The first is the stage's and is all a sharp read keeps. The second is the lean's. With the place next door kept with
the chance p it is (1 − p(1 − cos(π/K)))². At K = 2 a read then misses 0.19 sharp, 0.32 at p = 1/12, 0.48 at p = 0.2.

**For a fine read the two parts add.** With places w wide, once right round being 2π, it misses

> w²/12 + q²w²,

q² being the mean square of the fault, in places; for next door q² is p. So the lean misses 12 q² times what the
quantization loss is.

## In the cycle (computed)

**What the read misses is how far off home is.** The mean square of what home is off after a read, along the line,
came to the two parts together, within three in a hundred, sharp or leaning, on one line and by quarter turns. In
thousandths of what the whole move takes, by quarter turns:

| The answer | places as wide as the step | half as wide |
| --- | --- | --- |
| sharp | 101 | 22 |
| next door, 1 in 20 | 186 (116 and 70) | 36 (22 and 13) |
| next door, 1 in 5 | 690 (203 and 487) | 83 (24 and 58) |
| a width of its own, one move | 1,304 (304 and 1,000) | 1,065 (65 and 1,000) |
| a width of its own, three moves | 10,924 (1,924 and 9,000) | 9,413 (413 and 9,000) |

In brackets are the quantization loss and the lean's part.

- **A lean that goes with the places** is mended by narrower ones, both parts falling together: half the width misses
  a fifth to an eighth as much.
- **A lean with a width of its own** misses its own square whatever the places are. Narrower places take away the
  quantization loss and nothing else, and bring little.
- **A thing that holds still** is closed in on more slowly: K doubles 1.00 times a read sharp, 0.86 at p = 1/12, 0.68
  at 0.2, 0.41 at 0.4. By the half 1.53, 1.38, 1.20 and 0.96.

## R1912 said by what is missed

By places as wide as the step, home cannot run away on any lines while q² is under 1/12. That is where the lean misses
as much as the quantization loss does. So:

> By places as wide as home's last step, home cannot run away on any lines while the lean misses less than the
> quantization loss.

By places F of a step it is 4/F² − 3 times the loss: 13 times by the half. It is the same condition and no new one.

## Limits

- The two parts add for small places; at a small K they multiply, as above.
- Alike at every place, alike to either side, moves not told by the ones before.
- What a read misses is told of a thing as likely anywhere in its place. In the cycle it nearly is.
- Home goes to the middle of the kept place. All the kept places together, weighed, would do better with a wide lean
  (`plans/leaning-k.md`).
- That lumping and noise add is ordinary (Bennett 1948, Widrow 1956). The condition said by the two losses was not
  searched for.

## Ruled, 27 December 2026 (R1914; Tom: "yes.   help me understand")

*What a leaning read misses is the quantization loss and the lean's own part together, and by places as wide as home's
last step home cannot run away, on any line, while the lean's part is the smaller.*

It is enough and not always needed: a lean with a width of its own misses more than the loss, and home does not run
away.
