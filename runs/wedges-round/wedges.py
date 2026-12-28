"""Wedges cut on squared paper, laid side by side round a post: which come round exactly? For the page wedges-round.html.
Section 6a's "Why there are four exact points" (C6a.12) and section 15b's "Which thumbs give exact points" (C6a.13), beside runs/prime-share/exact-points.py and thumbs.py, whose claims these are.
A wedge with its corner a squares along and b up, on paper whose squares are t times as tall as wide, is a + b t i; n of them close when its n-th power is a whole number above 0. In whole numbers throughout, M being t squared.
Run: python3 -I runs/wedges-round/wedges.py
"""
from math import atan2, sqrt, pi, gcd
def closes(a, b, M, most):
    A, B = 1, 0
    for n in range(1, most + 1):
        A, B = A * a - M * B * b, A * b + B * a
        if B == 0 and A > 0: return n
def off(a, b, M, n): t = n * atan2(b * sqrt(M), a) / (2 * pi); return abs(t - round(t))
for name, M in (("square", 1), ("twice as tall", 4), ("root 2 as tall", 2), ("root 3 as tall", 3)):
    C = {(a, b): closes(a, b, M, 400) for a in range(1, 25) for b in range(1, 25) if gcd(a, b) == 1}; yes = {k: n for k, n in C.items() if n}; no = [k for k, n in C.items() if not n]
    near = min((off(a, b, M, n), a, b, n) for a, b in no for n in range(1, 241))
    print(f"{name}: of {len(C)} wedges {len(yes)} close within 400: " + (", ".join(f"{a} along {b} up, {n} of them" for (a, b), n in yes.items()) or "none") + f"; the nearest of the others in 240: {near[1]} along {near[2]} up, {near[3]} of them, {near[0]:.1e} of a round off")
for a, b in ((2, 1), (3, 1), (3, 2)):
    best, L = 1, []
    for n in range(1, 241):
        d = off(a, b, 1, n)
        if d < best: best = d; L.append(f"{n} ({d:.5f})")
    print(f"{a} along {b} up, nearer and nearer, of a round:", ", ".join(L))
