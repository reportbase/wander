"""The numbers of the first page of Reads and Writes and of its claims page, worked out again (plans/opening-claims-cold.md).

Run from the repository root:  python3 -I runs/opening-claims-cold/check.py
Exact arithmetic or closed forms, but for the lines marked "drawn" (seed 7). No measured data.
"""
import re
from collections import Counter
from fractions import Fraction as F
from math import atan, cos, cosh, gamma, log, log2, pi, sin, sqrt, tan

import numpy as np

PAPER, CLAIMS = "papers/reads-and-writes.md", "papers/reads-and-writes-claims.md"


def loss(K):
    x = pi / (2 * K)
    return 1 - (sin(x) / x) ** 2


print("[1] THE FIRST PAGE")
print(f"loss at K = 2: {loss(2):.4f}; K² times the loss at K = 200: {200**2 * loss(200):.4f}, against π²/12 = {pi**2 / 12:.4f}")

# A thing that holds still, the next places half as wide as home's last step: a chain of two kinds of step.
# After a step of half a place the thing is anywhere within two of the new places of home (four places, alike);
# after a step of a place and a half it is within two thirds of one, so in one of the two next to home.
half, other = F(2, 3), F(1, 3)                       # where the chain rests: half -> half or other alike, other -> half
assert half == half / 2 + other and other == half / 2
print(f"still thing, half the step: {float(half) * 2 + float(other) * log2(4 / 3):.3f} bits a read (2 bits after a "
      f"half step, {log2(4 / 3):.3f} after a step and a half)")
print(f"½²/12 = 1/{12 * 4}; the bound by the half: steps at most 2 moves, so the loss at most (2·½)²/12 = 1/12")
s = sum(F(1, 16) ** n for n in range(1, 40))
print(f"one jump and a long rest, home's miss after each read: 1/16 + 1/256 + … = {float(s):.6f} = 1/{round(1 / float(s))}")


def moving(sigma, n=400_000, seed=7):
    r = np.random.default_rng(seed)
    home = thing = 0.0
    step, out = sigma, []
    for m in r.normal(0, sigma, n):
        thing += m
        K = max(2, int(np.ceil(pi / (abs(step) / 2))) if step else 2)
        w = pi / K
        gap = (thing - home + pi) % (2 * pi) - pi
        step = (np.floor(gap / w) + 0.5) * w
        home += step
        out.append(w * w / 12)
    return np.mean(out) / sigma**2


v = moving(0.05)
print(f"moving by a bell, half the step (drawn): loss = {v:.4f} of what the move takes = 1/{1 / v:.1f}")
print("fisheye next to home under a tenth, a hundredth, a thousandth from K =",
      [next(K for K in range(2, 999) if sqrt(1 + tan(pi / (2 * K)) ** 2) - 1 < x) for x in (0.1, 0.01, 0.001)])
print(f"a kept place's two ends, α = 2 cos ℓ, ℓ = π/2K: {2 * cos(pi / 4):.4f} at K = 2 (√2), {2 * cos(pi / 32):.4f} at 16")
t = tan(pi / 14)
cr = lambda a, b, c, d: (c - a) * (d - b) / ((c - b) * (d - a))
print(f"cross-ratio of four edges at K = 7: {cr(*[tan(j * pi / 14) for j in range(4)]):.6f}, 4/(3 − t²) = {4 / (3 - t * t):.6f}")

print("\n[2] THE PAGES' OWN COUNTS")
L = open(PAPER).read().split("\n")
i = next(k for k, l in enumerate(L) if l.startswith("| Dropped or changed"))
n = 0
while L[i + 2 + n].startswith("|"):
    n += 1
print(f"cases in the first page's table: {n}")
rows, sec = [], None
for l in open(CLAIMS).read().split("\n"):
    if l.startswith("### "):
        sec = l[4:].split(".")[0]
    if re.match(r"\| C\w*\.\d+ \|", l):
        rows.append([sec] + [c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]])
print("claim rows:", len(rows), dict(Counter(r[3] for r in rows)))
print("rows of kind premise:", [r[1] for r in rows if r[3] == "premise"])
blank = [r for r in rows if r[5] == ""]
print(f"blank under Searched: {len(blank)}, of them classical {sum(r[3] == 'classical' for r in blank)}; by kind",
      dict(Counter(r[3] for r in blank)))
apart = [r[1] for r in rows if r[0].startswith("§") and not r[7].startswith(r[0] + " ")]
print("rows under one section whose place is in another:", apart)
C = next(r for r in rows if r[1] == "C0.5")[2]
print("C0.5 says:", re.search(r"[\w-]+ cases", C).group(0))

print("\n[3] THE ROWS")
print("C9.2, parallax from the ends of a link, both reads off by the same small turn e; k in half-links from its middle")
for k in (0.1, 0.5, 1, 2, 4):
    a, e = atan(1 / k), 1e-6
    d = abs(1 / tan(a - e) - k) / e
    print(f"   k = {k}: the depth off by {d:.3f} e, which is {d / k:.3f} e of itself; (k + 1/k) = {k + 1 / k:.3f}")
print("C8.3, the cull's span, last edge over first:",
      ", ".join(f"K = {K}: {1 / tan(pi / (2 * K)) ** 2:.3f}, (2K/π)² = {(2 * K / pi) ** 2:.3f}" for K in (2, 3, 8, 128)))


def turn(axis, a):
    return np.array([cos(a / 2), *(sin(a / 2) * np.array(axis, float))])


def then(p, q):
    return np.array([p[0] * q[0] - p[1:] @ q[1:], *(p[0] * q[1:] + q[0] * p[1:] + np.cross(p[1:], q[1:]))])


x, y, a = (1, 0, 0), (0, 1, 0), pi / 18
q = then(then(turn(x, a), turn(y, a)), then(turn(x, -a), turn(y, -a)))
print(f"C10.11, there and back about two axes, a thirty-sixth of a round each (10°): left turned by "
      f"{2 * np.arccos(min(1, abs(q[0]))) * 180 / pi:.3f}°, so two turns do not close")
nxt = {1: 2, 2: 3, 3: 2}
seen, p = [], 1
while p not in seen:
    seen.append(p)
    p = nxt[p]
print(f"C5.5, 1 → 2 → 3 → 2: every place has a next and none is last; the steps from 1 come back to {p}, not to 1")
print("C5.50, the most left after two reads, by the line F on the part: max(F/2, 1/2) =",
      ", ".join(f"F = {f}: {max(f / 2, 0.5)}" for f in (0.5, 1, 1.5, 1.9)))
print("C7.8, half-slopes n/m up to 12 that relating by themselves brings home:", end=" ")


def home(s, most=48):
    v = (1, 0)
    for _ in range(most):
        v = (v[0] * s[0] - v[1] * s[1], v[0] * s[1] + v[1] * s[0])
        if v[1] == 0:
            return True
    return False


print(sorted({str(F(b, a)) for a in range(1, 13) for b in range(-12, 13) if home((a, b))}))
even = sum(1 for n in range(0, 7) for a in range(n + 1) for b in range(n - a + 1) if n % 2 == 0)
print(f"C11.7, monomials in three to degree 6: {sum((n + 1) * (n + 2) // 2 for n in range(7))}, of even degree {even}")


def kept(K, what):
    """The share K cells of equal weight keep of the Fisher information of a Cauchy, whose whole is 1/2.

    what = "nexus": of ln s, s = b/a from 0 without end, the K cells the relation's own.
    what = "centre": of the middle of a Cauchy on a whole line, K cells of the line.
    """
    if what == "nexus":                               # d/dt of the weight below an edge s e^-t, at t = 0
        flow = [0] + [(2 / pi) * sin(j * pi / (2 * K)) * cos(j * pi / (2 * K)) for j in range(1, K)] + [0]
    else:                                             # d/dm of the weight below an edge x - m
        flow = [0] + [sin(j * pi / K) ** 2 / pi for j in range(1, K)] + [0]
    return 2 * sum((flow[j + 1] - flow[j]) ** 2 * K for j in range(K))


print("\n[4] THE TERMS, AND FOUR CASES\nthe quantization loss: the share kept of where the nexus sits, sinc²(π/2K), and of a Cauchy's centre")
for K in (2, 3, 4, 8):
    print(f"   K = {K}: 1 - loss = {1 - loss(K):.4f}; the nexus {kept(K, 'nexus'):.4f}; the centre {kept(K, 'centre'):.4f}")
print("the whole's total by members:", ", ".join(f"{n}: {2 * pi ** (n / 2) / gamma(n / 2) / 2**n:.4f}" for n in (2, 3, 4, 5)),
      "(π/2 = 1.5708 at two and at three)")
t, s, n = sqrt(2) - 1, 1.0, 1
ang = atan(1 / t)
while abs(sin(n * ang)) > 1e-9:
    n += 1
print(f"a thumb of √2 - 1, t² no fraction: the ratio 1 related with itself comes home after {n} steps, so t² has to be a fraction")


def middle(cdf, lo=1e-9, hi=1e6):
    for _ in range(200):
        m = sqrt(lo * hi)
        lo, hi = (m, hi) if cdf(m) < 0.5 else (lo, m)
    return lo


halfc = lambda x, m: 2 / pi * atan(x / m)
expo = lambda x, m: 1 - 2 ** (-x / m)
for name, c in (("falling as the half-Cauchy", halfc), ("as exponentials", expo)):
    print(f"C1.7, streams of medians 1 and 4 {name}, the first a tenth, a half, nine tenths:",
          ", ".join(f"{middle(lambda x: f * c(x, 1) + (1 - f) * c(x, 4)):.2f}" for f in (0.1, 0.5, 0.9)))
for ratio, name in ((1, "as wide as"), (0.5, "half"), (0.3, "three tenths of")):
    r = np.random.default_rng(7)
    home = thing = 0.0
    m2, out = 1.0, []
    for m in r.normal(0, 1, 300_000):
        thing += m
        w = ratio * sqrt(m2)
        step = (np.floor((thing - home) / w) + 0.5) * w
        home += step
        m2 += (step * step - m2) / 10
        out.append(w * w / 12)
    print(f"places {name} the mean of ten steps, a bell's moves (drawn): loss {np.mean(out):.4f} of what the move takes")
