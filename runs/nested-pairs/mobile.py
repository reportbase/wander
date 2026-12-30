"""n members written as relations of two, nested, in fractions (30 Dec 2026; C2.15, `hanging-mobile.html`).

A rod with weights p and q at its ends is level at q/(p + q) from p's end (the lever). From the n - 1 places alone every
member's share comes back, whichever way the n were hung; with every place put at the middle it does not, unless each
rod's two sides weigh alike; with one place missing it does not.
"""
from fractions import Fraction as F
from random import Random
R = Random(74)

def ways(s):
    if len(s) == 1: return [s[0]]
    h, t, out = s[0], s[1:], []
    for m in range(2 ** len(t) - 1):
        l = [h] + [x for i, x in enumerate(t) if m >> i & 1]; r = [x for i, x in enumerate(t) if not m >> i & 1]
        out += [(x, y) for x in ways(l) for y in ways(r)]
    return out

heavy = lambda t, w: w[t] if isinstance(t, int) else heavy(t[0], w) + heavy(t[1], w)
places = lambda t, w: [] if isinstance(t, int) else [F(heavy(t[1], w), heavy(t, w))] + places(t[0], w) + places(t[1], w)

def back(t, p):
    out, it = {}, iter(p)
    def go(n, s):
        if isinstance(n, int): out[n] = s; return
        x = next(it); go(n[0], s * (1 - x)); go(n[1], s * x)
    go(t, F(1)); return out

for n in range(2, 7):
    W = ways(list(range(n))); right = mid = short = all_ = 0
    for t in W:
        for _ in range(20 if n < 6 else 5):
            w = [R.randint(1, 60) for _ in range(n)]; p = places(t, w); true = {i: F(w[i], sum(w)) for i in range(n)}
            assert len(p) == n - 1
            all_ += 1; right += back(t, p) == true; mid += back(t, [F(1, 2)] * (n - 1)) == true
            j = R.randrange(n - 1); q = list(p); q[j] = p[j] / 2; short += back(t, q) == true
    assert right == all_ and short == 0
    alike = sum(back(t, [F(1, 2)] * (n - 1)) == {i: F(1, n) for i in range(n)} for t in W)
    print(f'{n} members: {len(W)} ways, {n - 1} places each; shares back {right} of {all_}; by the middles {mid}; one place wrong {short}; all alike, by the middles {alike} of {len(W)} ways')
t = ((0, 1), (2, 3)); a = places(t, [2, 5, 1, 4])[0]; assert a == places(t, [6, 1, 3, 2])[0]
print('the outer place with the pairs 7 and 5 shared out two ways inside:', a, places(t, [6, 1, 3, 2])[0])
