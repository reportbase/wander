#!/usr/bin/env python3
"""Section 5 of Reads and Writes read cold a fourth time (27 December 2026): the points that a calculation settles.
   python3 -I runs/section-5-cold/fourth.py      (numpy; under half a minute)
A check of the paper's own sentences. The streams are made here, so nothing in it is evidence about the world."""
import math
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(20261227)
two = lambda x: f"{x:.3f}"


def head(t):
    print("\n" + t)


# ------------------------------------------------------------------ 1
head("1. A FIXED STEP, K = 2: the mean distance before a read against (s/σ + σ/s)/2, in σ, the step σ, the thing "
     "always in the slots next to home")
n = 400000


def follow(moves, s):
    d, tot, sq = 0.0, 0.0, 0.0
    for m in moves:
        d += m
        tot += abs(d)
        sq += d * d
        d -= s if d >= 0 else -s
    return tot / len(moves), math.sqrt(sq / len(moves))


bell = rng.normal(size=n)
for name, r in [("no move told by the ones before", 0.0), ("each move leans the way of the last, by 0.5", 0.5),
                ("each leans the other way, by 0.5", -0.5)]:
    e = np.empty(n)
    e[0] = bell[0]
    c = math.sqrt(1 - r * r)
    for i in range(1, n):
        e[i] = r * e[i - 1] + c * bell[i]
    a, b = follow(e.tolist(), 1.0)
    print(f"  {name:46s} mean distance {two(a)}   (the sentence gives 1.000)")

# ------------------------------------------------------------------ 2
head("2. ONE JUMP OF 1 AND A REST, places half as wide as the step: the losses, by which side home stood on before it")


def jump(d, reads=14):
    home, thing, step = F(1) + F(d), F(1), F(1)      # home had been d off the thing, and the thing goes on by 1
    loss, own, offs = F(0), F(0), []
    for _ in range(reads):
        w = abs(step) / 2
        loss += w * w / 12
        new = home + (math.floor((thing - home) / w) + F(1, 2)) * w
        step, home = new - home, new
        own += (thing - home) ** 2
        offs.append(abs(thing - home))
    return loss, own, offs


for d in (F(1, 10 ** 9), F(-1, 10 ** 9)):
    l, o, offs = jump(d)
    print(f"  home a hair {'past' if d > 0 else 'short of'} the thing: losses {float(l):.5f}, home's own misses {float(o):.5f}, "
          f"off after each read {[str(x.limit_denominator(4096)) for x in offs[:4]]}")
print(f"  11/480 = {11 / 480:.5f} and 1/15 = {1 / 15:.5f}, whichever side home stood on: right as they stand")

# ------------------------------------------------------------------ 3
head("3. THE READ'S SUM: c_k is the mean of w^2k, w = (1 + is)/(1 - is); the sum is even when every |c_k|^n is nothing")


def c(s, k):
    return abs(np.mean(((1 + 1j * s) / (1 - 1j * s)) ** (2 * k)))


m = 400000
half = rng.random(m) < 0.5
two_heaps = np.where(half, np.exp(0.1 * rng.normal(size=m)), 0.01 * np.exp(0.1 * rng.normal(size=m)))
print(f"  half the ratios near the nexus and half near home: |c1| {c(two_heaps, 1):.4f}, |c2| {c(two_heaps, 2):.4f}, "
      f"so by |c1|^n the sum would be even at once, and by |c2|^n it is not after ten: {c(two_heaps, 2) ** 10:.2f}")
for name, s in [("lognormal, spread 1", np.exp(rng.normal(size=m))), ("exponential", rng.exponential(size=m)),
                ("even from 0 to 1", rng.random(m)),
                ("even from 0 to 1, or 100 times that, half and half", rng.random(m) * np.where(half, 1, 100))]:
    med = np.median(s)
    ts = med * np.exp(np.linspace(-3, 3, 241))
    v = [c(s[:60000] / t, 1) for t in ts]
    i = int(np.argmin(v))
    print(f"  {name:52s} |c1| at the median {c(s / med, 1):.3f}; least {min(v):.3f}, at {ts[i] / med:.2f} of the median")
x = rng.standard_cauchy(size=(2000, 1000))
q = np.quantile(np.abs(x.sum(axis=1)) / math.sqrt(1000), 0.5)
print(f"  a writer's sum of 1,000 of the Cauchy's own ratios, over root n: middle size {q:.1f}, and it grows as root n; no Gaussian")

# ------------------------------------------------------------------ 4
head("4. THE NUMBER SYSTEM: the exchange s -> 1/s as an act on w = (1 + is)/(1 - is), and on w up to sign")
w = lambda s: (1 + 1j * s) / (1 - 1j * s)
s = np.array([0.3, 0.7, 2.5, 11.0])
print("  w(1/s) against 1/w(s), the negation where home, w = 1, is zero:", np.round(np.abs(w(1 / s) - 1 / w(s)), 3))
print("  w(1/s) against -1/w(s):                                       ", np.round(np.abs(w(1 / s) + 1 / w(s)), 12))
print(f"  the nexus is w = {complex(np.round(w(1), 3))}: order 4 as w, order 2 when w and -w are one place, which is the ring")

# ------------------------------------------------------------------ 5
head("5. THE SIEVE'S COUNTS over 3,000 places")
N = 3000
primes, cross = 0, 0
written = [0] * (N + 1)
for p in range(2, N + 1):
    if not written[p]:
        primes += 1
        for q in range(2 * p, N + 1, p):
            written[q] += 1
            cross += 1
print(f"  rings begun {primes}, crossings written past the place each was begun on {cross}")

# ------------------------------------------------------------------ 6
head("6. FIGURES WORKED AGAIN, and right")
sinc2 = lambda K: (math.sin(math.pi / 2 / K) / (math.pi / 2 / K)) ** 2
print(f"  held at K = 2: {sinc2(2):.4f}, 8/pi^2 {8 / math.pi ** 2:.4f}; at K = 3 9/4 over (pi/2)^2 {2.25 / (math.pi / 2) ** 2:.4f}, "
      f"{sinc2(3):.4f}")


def ring_bits(sigma):
    x = np.arange(-6, 7)
    u = (np.arange(4096) + 0.5) / 4096
    p = sum(np.exp(-((u + j) ** 2) / 2 / sigma ** 2) for j in x)
    p /= p.mean()
    return float(np.mean(p * np.log2(np.maximum(p, 1e-300))))


print("  an amount knocked by a hundredth of a round, bits after 1, 10 and 1,000 knocks:",
      [round(ring_bits(0.01 * math.sqrt(k)), 2) for k in (1, 10, 1000)])


def places_bits(P, sigma, acts):
    h = 1 / P
    f = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
    row = np.array([sum(f(((j + 0.5) * h + r) / sigma) - f(((j - 0.5) * h + r) / sigma) for r in (-1, 0, 1))
                    for j in (np.arange(P) + P // 2) % P - P // 2])
    lam = np.fft.fft(row)
    p = np.maximum(np.real(np.fft.ifft(lam ** acts)), 0)
    p = p[p > 0]
    return math.log2(P) + float(np.sum(p * np.log2(p)))


print(f"  eight places put back at each act: {places_bits(8, 0.01, 1000):.2f} bits after 1,000, {places_bits(8, 0.01, 10 ** 6):.3f} "
      f"after a million; at every fifth, {places_bits(8, 0.01 * math.sqrt(5), 200):.2f}; thirty-two {places_bits(32, 0.01, 1000):.2f}")
print(f"  no range: {math.log2(math.pi):.3f}, out by 2, 10, 1,000: "
      f"{[round(math.log2((r + 1 / r) / 2), 2) for r in (2, 10, 1000)]}; far out the posit's {math.log2(4 / math.pi):.3f} more, "
      f"the buckets' {math.log2(math.pi / 2):.3f} less; 2^40 to 2^41 takes "
      f"{-math.log2(2 / math.pi * (math.atan(2.0 ** -40) - math.atan(2.0 ** -41))):.1f}")
print(f"  goes for sixteen bits: 2^16/4 = {2 ** 16 // 4}, waits doubled {sum(2 ** j for j in range(15))}")
t = np.linspace(0, 1, 200001)
print(f"  three members' weight inside the nexus {np.trapezoid(t ** 2 / (1 + t ** 2) ** 2, t) / (math.pi / 4):.5f}; "
      f"its which {2 - 1 / math.log(2):.5f} bits")
erf = math.erf
for mu, sp in ((0.05, 1.0), (0.05, 0.5), (0.05, 2.0)):
    e = [math.log(math.tan(j * math.pi / 16)) if 0 < j < 8 else (-99 if j == 0 else 99) for j in range(9)]
    f = lambda z: 0.5 * (1 + erf((z - mu) / sp / math.sqrt(2)))
    p = np.array([f(e[j + 1]) - f(e[j]) for j in range(8)])
    print(f"  D over the square of the lean, spread {sp}: {float(np.sum(p * np.log(p / p[::-1]))) / mu ** 2:.2f}", end="")
print()
print("  1/3, 1/6 of w^2 over w^2/12:", (1 / 3) * 12, (1 / 6) * 12, "; (1/2 + m) under 4m from m =", 1 / 6)

# ------------------------------------------------------------------ 7
head("7. K THE NEAREST WHOLE NUMBER, by the half, against K the least that is large enough: moves of +60 and -75 degrees, once\n"
     "   right round being 360, turn about, each a hair more")


def cycle(moves, top, how, start):
    home, thing = 0.0, start[0]
    step, W, S = start[1], [], []
    for m in moves:
        thing += m
        x = 2 * math.pi / abs(step)
        K = max(2, min(top, math.floor(x + 0.5) if how == "nearest" else math.ceil(x - 1e-9)))
        w = math.pi / K
        new = home + (math.floor((thing - home) / w) + 0.5) * w
        step, home = new - home, new
        W.append(w)
        S.append(step)
    r = lambda v: math.sqrt(sum(a * a for a in v[200:]) / len(v[200:]))
    return r(W), r(S), r(moves)


mv = [math.pi / 3 + 1e-6 if i % 2 == 0 else -5 * math.pi / 12 - 1e-6 for i in range(600)]
starts = [(x * math.pi / 48 - 5e-7, y * math.pi / 24) for x in range(-24, 25) for y in range(3, 25)]
for how in ("nearest", "least"):
    W, S, r = max((cycle(mv, 100, how, z) for z in starts), key=lambda t: t[0])
    w0 = math.pi / 100
    print(f"  K the {how:8s}, the worst of {len(starts)} starts: the places' width {W:.3f} against the bound "
          f"(r + 2 root(r^2 + 3w^2))/3 = {(r + 2 * math.sqrt(r * r + 3 * w0 * w0)) / 3:.3f}; home's steps {S / r:.2f} times the "
          f"moves, against 2")
print(f"  a lean by places: with K the nearest the line is 5/8 of a step, so root(1/4 + p) has to be under 4/5: p under "
      f"{0.64 - 0.25:.2f}, and not 3/4")

# ------------------------------------------------------------------ 8
head("8. TWO ROUTES BY ANOTHER LAW, the chord's, K = 8 laid on both sides of home: a thing at 0.37")
F_ = lambda s: 0.5 + 0.5 * s / (1 + abs(s))
inv = lambda u: (2 * u - 1) / (1 - abs(2 * u - 1))


def signs(s, k):
    a = 0
    for _ in range(k):
        a = 2 * a + (s > 0)
        s = (s - 1 / s) / 2
    return a


held = int(F_(0.37) * 8)
print(f"  held whole it is in slot {held}; by its own signs in slot {signs(0.37, 3)}; by the signs of its slot's middle in "
      f"slot {signs(inv((held + 0.5) / 8), 3)}")
print("  every slot's middle comes to its own slot at K = 8:", all(signs(inv((j + 0.5) / 8), 3) == j for j in range(8)),
      " at K = 32:", all(signs(inv((j + 0.5) / 32), 5) == j for j in range(32)))

# ------------------------------------------------------------------ 9
head("9. WHERE A THING LIES IN ITS PLACE before a read, by a bell's moves, places w wide that do not change")
for wd in (0.25, 0.5):
    m = 2000000
    x = np.abs(wd * (rng.random(m) - 0.5) + rng.normal(size=m))
    k = np.floor(x / wd).astype(int)
    off = x / wd - k - 0.5
    extra = ((k + 0.5) * wd) ** 2 - x ** 2 + (off * wd) ** 2       # what the lean adds to the step's square: 2 x lean x middle
    row = [f"{off[k == j].mean():+.3f}" for j in range(0, int(2.5 / wd), max(1, int(0.5 / wd)))]
    print(f"  w = {wd} of the moves' spread: toward home, in parts of a place, every half spread out: {row}; "
          f"of the step's extra square the two places by home give {extra[k == 0].sum() / extra.sum():.3f}")

# ------------------------------------------------------------------ 10
head("10. TWO READS OF PAINTS THAT LEAN, n draws each, n D = 4.8, K = 8: guesses wrong, by how nearer is measured")
edges = np.tan(np.arange(1, 8) * np.pi / 16)
for sp in (0.5, 1.0, 2.0):
    mu = 0.05 * sp
    e = np.concatenate([[-99], np.log(edges), [99]])
    p = np.diff([0.5 * (1 + math.erf((z - mu) / sp / math.sqrt(2))) for z in e])
    D = float(np.sum(p * np.log(p / p[::-1])))
    nn = int(round(4.8 / D))
    A, B = rng.multinomial(nn, p, 40000).astype(float), rng.multinomial(nn, p, 40000).astype(float)
    plain = lambda a, b: ((a - b) ** 2).sum(1)
    weighed = lambda a, b: ((a - b) ** 2 / np.maximum(a + b, 1)).sum(1)
    out = [float(np.mean(f(A, B[:, ::-1]) < f(A, B))) for f in (plain, weighed)]
    print(f"  spread {sp}, n = {nn}: squares {out[0]:.3f}, squares over the two counts together {out[1]:.3f}")

# ------------------------------------------------------------------ 11
head("11. SMALLER")
print(f"  a far first read: K = 8, the farthest place kept, a step of {7.5 * math.pi / 8:.3f}, so the next K is "
      f"{max(2, round(2 * math.pi / (7.5 * math.pi / 8)))}")
y = 2.7
g = (y - 1) / (y + 1)
same = 0
for u in rng.random(2000):
    one, both, a, b = math.tan(u * math.pi / 2), math.tan((u - 0.5) * math.pi), 0, 0
    for _ in range(7):
        k = one > 1
        a, one = 2 * a + k, ((one - 1 / one) / 2 if k else 2 * one / (1 - one * one))
        j = both > 0
        b, both = 2 * b + j, (both - 1 / both) / 2
    same += a == b == int(u * 128)
print(f"  one weight fraction laid on one side of home and on both, K = 128: the same slot {same} times of 2000")
print(f"  the eighth turn takes the law 1/(2(1 + |s|)^2), a share as likely anywhere, to 1/(4 s^2) past the nexus: at {y}, "
      f"{0.5 / (1 + g) ** 2 * 2 / (y + 1) ** 2:.5f} and {1 / 4 / y ** 2:.5f}")

# ------------------------------------------------------------------ 12, added with the repairs
head("12. THE FOUR PLACES NEAREST HOME, places by the half and K made the nearest whole number")
bad = 0
for K in range(2, 400):
    for k in range(K):  # the kept place is the k-th from home, so the step is k + 1/2 places, and the next K is 2 pi over it
        K2 = max(2, math.floor(F(2 * K) / F(2 * k + 1, 2) + F(1, 2)))
        bad += F(1, 2 * K) > F(2, K2)  # half the kept place against two of the next read's, once half round being 1
print(f"  a thing that holds still is outside them after a read in {bad} cases of all first places kept, K = 2 to 399")
