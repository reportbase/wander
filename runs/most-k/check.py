"""K held under a most: what the write loses. Lengths are in w, the narrowest place there can be, pi over the most K.

The read has even places right round, so a most to K is a narrowest place and nothing else. Home is an edge. The place
the thing is in is kept, home goes to its middle, by a step d, and the next places are half of d wide, or w where that
is more. Moves are small beside the whole round, so the ring is taken as a line. Two other ways of stepping are set
beside it, both with every place w wide: a step of a set size toward the kept side, and a step that grows by a share when
the side repeats and shrinks by one when it turns. Both go to the kept place's middle where it is not next to home.
"""
from fractions import Fraction as Fr
from random import Random
import numpy as np
N, T, SKIP = 4000, 1600, 400


def moves(kind, r, rng):
    m = rng.normal(0, r, N)
    if kind == "rests":
        m = m * np.sqrt(10) * (rng.random(N) < 0.1)
    return m


UP, DOWN = 1.33, 0.7


def run(way, kind, r, w=1.0, seed=1):
    rng = np.random.default_rng(seed)
    x, h = rng.uniform(-1, 1, N) * min(1, r), np.zeros(N)
    d, side = np.full(N, min(1.0, r)), np.ones(N)
    loss = miss = 0.0
    for t in range(T):
        x = x + moves(kind, r, rng)
        p = np.maximum(d / 2, w) if way == "clause" else np.full(N, w)
        y = x - h
        s = np.where(y >= 0, 1.0, -1.0)
        k = np.floor(np.abs(y) / p)
        mid = (k + 0.5) * p
        if way == "clause":
            d = mid
        else:
            near = np.full(N, r) if way == "set" else np.where(s == side, d * UP, d * DOWN)
            near = np.minimum(near, w / 2)
            d = np.where(k == 0, near, mid)
        side = s
        h = h + s * d
        if t >= SKIP:
            loss += np.mean(p * p) / 12
            miss += np.mean((x - h) ** 2)
    return loss / (T - SKIP), miss / (T - SKIP)


def still():
    """A thing at rest, exact: how closely all the kept places together tell it."""
    rng, by_clause, by_all = Random(2), set(), set()
    for _ in range(300):
        x = Fr(rng.randrange(1, 10 ** 6), 10 ** 6) * 7
        h, lo, hi = Fr(0), Fr(0), Fr(10)
        got = []
        for _ in range(40):
            k = abs(x - h) // 1
            s = 1 if x >= h else -1
            a, b = sorted((h + s * k, h + s * (k + 1)))
            lo, hi = max(lo, a), min(hi, b)
            got.append(hi - lo)
            h = (a + b) / 2
        by_clause.add(got[-1])
        h, lo, hi, last = Fr(0), Fr(0), Fr(10), None
        for n in range(40):
            k = abs(x - h) // 1
            s = 1 if x >= h else -1
            a, b = sorted((h + s * k, h + s * (k + 1)))
            lo, hi = max(lo, a), min(hi, b)
            if last is not None and n > 1:
                by_all.add((hi - lo) / last)
            last, h = hi - lo, (lo + hi) / 2
    return sorted(by_clause), sorted(by_all)


def bound():
    """rms width <= (r + 2 sqrt(r r + 3 w w))/3 for any moves: the worst found, as a share of the bound."""
    rng, worst = np.random.default_rng(3), 0.0
    for trial in range(400):
        size = 10 ** rng.uniform(-2, 2)
        m = size * rng.choice([-1, 1], 3000) * rng.choice([rng.random(3000), rng.random(3000) < rng.random(),
                                                          np.ones(3000)][trial % 3:][:1])[0]
        if trial % 4 == 0:
            m = np.abs(m)
        x = h = 0.0
        d, W = 0.0, 0.0
        for a in m:
            x += a
            p = max(d / 2, 1.0)
            y = x - h
            k = abs(y) // p
            d = (k + 0.5) * p
            h += d if y >= 0 else -d
            W += p * p
        r = np.sqrt(np.mean(m * m))
        worst = max(worst, np.sqrt(W / len(m)) / ((r + 2 * np.sqrt(r * r + 3)) / 3))
    return worst


def after_rest(way, rest, most=True):
    """Rest, then go on evenly by a: the farthest off, in a, for sizes a from w down to home's own miss at the end of the
    rest, by tenths of a doubling. Only how far off the thing is, y, is carried, so small misses keep their digits."""
    def read(y, d, side):
        p = max(d / 2, 1.0) if (way == "clause" and most) else (d / 2 if way == "clause" else 1.0)
        s, k = (1 if y >= 0 else -1), abs(y) // p
        if way == "clause" or k > 0:
            d = (k + 0.5) * p
        else:
            d = min(d * (UP if s == side else DOWN), 0.5)
        return y - s * d, d, s
    y, d, side = 0.3, 1.0, 1
    for _ in range(rest):
        y, d, side = read(y, d, side)
    start, a, worst = (y, d, side), 1.0, 0.0
    least = 2.0 ** -rest if way == "clause" and most else max(abs(y), d)
    while a >= least and a > 1e-280:
        y, d, side = start
        for _ in range(60 + 4 * rest):
            y, d, side = read(y + a, d, side)
            worst = max(worst, abs(y) / a)
        a /= 2 ** 0.1
    return worst


def main():
    a, b = still()
    print("A thing at rest, places all w wide. All the kept places together tell it to, in w (exact):")
    print("  home at the kept place's middle:", ", ".join(map(str, a)))
    print("  home at the middle of what all have left: each read leaves", ", ".join(map(str, b)), "of what was left")
    print("\nThe clause by the half, with places never under w. r is the root of the mean square move, in w.")
    print("  loss: mean of place squared over 12.  floor: w squared over 12.  miss: mean square of thing from home")
    print("                 bell moves                          rests nine in ten")
    print("  r        loss/floor  loss/rr   miss/rr      loss/floor  loss/rr   miss/rr")
    for r in (0.01, 0.1, 0.25, 0.5, 1, 2, 4, 8, 16):
        L = [run("clause", k, r) for k in ("bell", "rests")]
        print("  %-7g" % r, "   ".join("%9.3f %10.4f %9.3f" % (l * 12, l / r / r, m / r / r) for l, m in L))
    print("\nWidth against its bound, any moves, the worst of 400 goes: %.3f of (r + 2 sqrt(rr + 3ww))/3" % bound())
    print("\nThe same most, stepping less than half a place. miss/rr:")
    print("            bell: clause   set step r   grows     rests: clause   set step r   grows")
    for r in (0.001, 0.01, 0.1, 0.25, 0.5, 1):
        o = []
        for k in ("bell", "rests"):
            o += [run("clause", k, r)[1], run("set", k, r)[1], run("grow", k, r)[1]]
        print("  %-7g" % r, "".join("%13.3f" % (v / r / r) for v in o))
    print("\nRest, then even going: the farthest off, in moves; sizes from w down to home's miss after the rest, or, for")
    print("the clause with a most, down to w halved once for each read at rest")
    print("  reads at rest      clause, no most   clause, most   step that grows, most")
    for n in (10, 20, 40, 80, 160):
        print("  %-14d %17.2f %14.4g %14.2f" % (n, after_rest("clause", n, most=False), after_rest("clause", n),
                                                after_rest("grow", n)))


if __name__ == "__main__":
    main()
