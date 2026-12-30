"""The next read's places laid by home's last step, taken again and again (plans/step-again.md).
Exact in whole numbers where it says exact; the rest is made streams, what follows from the premises and no evidence about the world."""
from fractions import Fraction as F
from math import atan, pi, ceil, floor, sqrt, log2
import random
random.seed(5)

# 1. The laying. A step is a pair (p, q), slope q/p. From home (1, 0) take it again until a is no longer above 0: only whole numbers and one sign.
def laid(p, q):
    a, b, n = 1, 0, 0
    while a > 0: a, b, n = a*p - b*q, b*p + a*q, n + 1
    return n, a == 0
bad = whole = 0; N = 3000
for _ in range(N):
    q = random.randint(1, 60); p = random.randint(q, 60*q); n, w = laid(p, q)
    x = (pi/2)/atan(q/p); k = round(x) if abs(x - round(x)) < 1e-9 else ceil(x)
    bad += n != k; whole += w
print(f"1. {N} steps of whole numbers: times until it reaches across = the first count whose places are no wider than the step, wrong {bad}; it lands just on it in {whole}")
W = [(p, q) for q in range(1, 41) for p in range(q, 41) if laid(p, q)[1]]
print("   steps up to 40 by 40 that land just on it, as slopes:", sorted({F(q, p) for p, q in W}))

# 2. A thing that holds still. The turn is told in parts of a quarter; exact fractions.
def still(K, d, how, n=14):
    """home at 0, thing at d (parts of a quarter, -1..1), K alike first; returns how far off after each read, and the steps"""
    w, off, st = F(1, K), [], []
    for _ in range(n):
        j = floor(abs(d)/w); lo, hi = j*w, min((j+1)*w, F(1)); m = (lo+hi)/2; s = m
        d = d - m if d >= 0 else d + m
        off.append(abs(d)); st.append(s)
        w = F(1, max(2, ceil(1/s))) if how == 'alike' else min(s, F(1, 1))
    return off, st
ok = tot = 0
for _ in range(2000):
    K = random.randint(2, 12); d = F(random.randint(-99999, 99999), 100000)
    off, st = still(K, d, 'again'); tot += 1
    ok += all(o <= s/1 for o, s in zip(off, st)) and all(b*2 == a for a, b in zip(st[1:], st[2:]))
print(f"2. a thing that holds still, {tot} starts, 14 reads: always within the step, and every step after the second just half the last (exact): {ok}")
h = 0
for _ in range(2000):
    st = still(random.randint(2, 12), F(random.randint(-99999, 99999), 100000), 'alike')[1]; h += all(b*2 == a for a, b in zip(st[1:], st[2:]))
print(f"   by K alike places, the first count, the same halving in {h} of 2000")

# 3. A thing that moves, both ways laid. Off and widths in the root mean square of the moves.
def run(move, how, sig, n=200000, K0=4):
    d = 0.3; w = 1/K0; se = sb = 0.0; m = 0; short = 0; big = 0.0
    for i in range(n):
        d += move()*sig
        while d > 1: d -= 2
        while d <= -1: d += 2
        if i > 100: se += d*d; m += 1; big = max(big, abs(d)); sb += log2(1/w)
        j = floor(abs(d)/w); lo, hi = j*w, min((j+1)*w, 1.0)
        if hi - lo < w*(1-1e-9): short += 1
        s = (lo+hi)/2; d = d - s if d >= 0 else d + s
        w = 1/max(2, ceil(1/s - 1e-12)) if how == 'alike' else min(s, 1.0)
    return sqrt(se/m)/sig, sb/m, short/n, big/sig
bell = lambda: random.gauss(0, 1)
rest = lambda: random.gauss(0, 1)*sqrt(20) if random.random() < .05 else 0.0
to = [1]
def turn(): to[0] = -to[0]; return to[0]
print("3. a thing that moves, 200,000 reads (computed): off just before a read, root mean square in the moves' own; bits, the mean of log2 K; reads that keep the short place")
for nm, mv in (('a bell', bell), ('mostly resting', rest), ('to and fro', turn), ('evenly on', lambda: 1.0)):
    for sig in (.01, .1, .3):
        r = [run(mv, how, sig) for how in ('alike', 'again')]
        print(f"   {nm:15s} move {sig:4}: K alike off {r[0][0]:.3f} bits {r[0][1]:.2f}  |  step again off {r[1][0]:.3f} bits {r[1][1]:.2f} short {r[1][2]:.4f}")

# 4. The same step laid as a length along the straight line, not as a relation: edges s, 2s, 3s ... (exact)
for s in (F(1), F(1, 2), F(1, 10)):
    e = [s*k for k in range(1, 5)]
    print(f"4. step {s}: as a relation it is across after {laid(s.denominator, s.numerator)[0]}; as a length after 1000 it is at {1000*s} thumbs, never across")
