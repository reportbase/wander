"""Two taps drip and only whose drip came next is kept. Which orders can two even taps leave, and how soon is a tap that drips by chance told?
Beside runs/even-acts/check.py, whose claim this is (balanced words, Morse and Hedlund 1940).  For the page two-taps.html, section 11's "What makes acts even" (C11.5).
Two even taps, b dripping s of the time and begun at f: the k-th drip is b's when floor(k s + f) goes up. The (s, f) that keep an order are a polygon.
Run: python3 -I runs/two-taps/taps.py   (seed 47)
"""
from fractions import Fraction as F
from itertools import product
from statistics import median
import random
def cut(P, a, b, c):
    Q = []
    for (x, y), (u, v) in zip(P, P[1:] + P[:1]):
        s, t = a * x + b * y + c, a * u + b * v + c
        if s >= 0: Q.append((x, y))
        if s * t < 0: k = s / (s - t); Q.append((x + k * (u - x), y + k * (v - y)))
    return Q
def even(w):
    P = [(F(0), F(0)), (F(1), F(0)), (F(1), F(1)), (F(0), F(1))]; S = 0
    for k, l in enumerate(w, 1):
        S += l
        for q in ((k, 1, -S), (-k, -1, S + 1)):
            P = cut(P, *q)
            if len(P) < 3: return False
    return sum(x * v - u * y for (x, y), (u, v) in zip(P, P[1:] + P[:1])) != 0
def caught(w):
    """how many drips in before two stretches as long differ by more than one in b's; None if never"""
    S = [0]; lo, hi = {}, {}
    for n, l in enumerate(w, 1):
        S.append(S[-1] + l)
        for L in range(1, n + 1):
            d = S[n] - S[n - L]; lo[L] = min(lo.get(L, d), d); hi[L] = max(hi.get(L, d), d)
            if hi[L] - lo[L] > 1: return n
for n in range(1, 13):
    W = list(product((0, 1), repeat=n)); e = [even(w) for w in W]; b = [caught(w) is None for w in W]; assert e == b
    if n in (4, 6, 8, 10, 12): print(f"{n:2d} drips: {len(W):4d} orders, {sum(e):3d} two even taps can leave, the same as by the stretches: {e == b}")
R = random.Random(47)
def order(how, n=400):
    s = R.uniform(.25, .75); f = R.random()
    if how == "even": return [int((k + 1) * s + f) - int(k * s + f) for k in range(n)]
    if how == "both by chance": return [int(R.random() < s) for _ in range(n)]
    T = [(i / (1 - s), 0) for i in range(1, n)]; t = 0
    while t < n: t += R.expovariate(s); T.append((t, 1))
    return [l for _, l in sorted(T)][:n]
for how in ("one by chance", "both by chance"):
    c = sorted(caught(order(how)) or 10**6 for _ in range(1000)); print(f"{how}: told by drip {c[500]} in half of 1,000, by {c[900]} in nine of ten, by {c[989]} in 99 of 100")
print("two even taps: never told in", sum(caught(order("even", 120)) is None for _ in range(200)), "of 200, 120 drips each")
flip = 0; m = 2000
for _ in range(m): w = order("even", 40); i = R.randrange(40); w[i] ^= 1; flip += caught(w) is not None
print(f"one drip of 40 called the other's: told in {flip / m:.3f} of {m}")
