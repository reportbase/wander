"""Walk round a pole in n straight steps, each square to the line to the pole and theta/n as long as you are far off: how far short of the whole way you come, and how much farther off you end.
Beside runs/elm, whose formula it is, (1 + i theta/n)^n.  For the page round-a-pole.html, section 11's "Euler's formula as a count of reads" (C11.9).
Run: python3 -I runs/round-a-pole/pole.py
"""
from fractions import Fraction as F
from math import atan, hypot, pi, sqrt
def step(s, t): return None if s is not None and s * t == 1 else -1 / t if s is None else (s + t) / (1 - s * t)  # two slopes composed; None the horizon
ok = 0; R = [(n, F(p, q)) for n in range(1, 41) for p, q in ((1, 1), (1, 2), (2, 3), (7, 5), (3, 1))]
for n, t in R:
    s = F(0); x, y = F(1), F(0)
    for _ in range(n): s = step(s, t); x, y = x - t * y, y + t * x   # the slope composed, and the place walked to
    ok += (s is None if x == 0 else s == y / x) and x * x + y * y == (1 + t * t) ** n
print(f"in fractions, the place walked to has the slopes composed and is (1 + t^2)^(n/2) off: {ok} of {len(R)}")
def walk(n, th, how):
    x, y, a = 1.0, 0.0, 0.0
    for _ in range(n):
        r = hypot(x, y); c = th / n / (r if how == "one length" else 1); a += atan(c); x, y = x - c * y, y + c * x
        if how == "rope": r = hypot(x, y); x, y = x / r, y / r
    return 1 - a / th, hypot(x, y) - 1
for name, th in (("once round", 2 * pi), ("half round", pi)):
    print(name)
    for n in (6, 12, 24, 48, 96, 192, 384, 768):
        s, d = walk(n, th, "share"); u, _ = walk(n, th, "rope"); v, e = walk(n, th, "one length")
        assert abs(s - u) < 1e-12 and abs(s - (1 - n / th * atan(th / n))) < 1e-12 and abs(d + 1 - (1 + (th / n) ** 2) ** (n / 2)) < 1e-9 * (d + 1) and abs(e + 1 - sqrt(1 + th * th / n)) < 1e-9
        print(f"   {n:3d} steps: short by {s:.5f} of the way, the same on a rope; {d + 1:8.4f} times as far off | all one length: short by {v:.5f}, {e + 1:.4f} times")
    a, b = [walk(n, th, "share") for n in (3072, 6144)], [walk(n, th, "one length") for n in (3072, 6144)]
    print(f"   twice the steps, of 3,072: the shortfall over {a[0][0] / a[1][0]:.3f}, the distance over {a[0][1] / a[1][1]:.3f}; all one length: over {b[0][0] / b[1][0]:.3f} and {b[0][1] / b[1][1]:.3f}")
print(f"a thousand steps, half round: {(1 + (pi / 1000) ** 2) ** 500:.3f} times as far off")
