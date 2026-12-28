"""Round a shape by its corners: at each one is kept only the next side against the last, how far to turn and how much longer.  Exact, in fractions.
A pair is a number x + iy of fractions; the next side is the pair times the last.  For the page round-a-shape.html, section 9's "A chain of pivots" (C9.4).
Run: python3 -I runs/round-a-shape/walk.py
"""
from fractions import Fraction as F
import random
mul = lambda p, q: (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0]); add = lambda p, q: (p[0] + q[0], p[1] + q[1]); sub = lambda p, q: (p[0] - q[0], p[1] - q[1]); norm = lambda p: p[0] ** 2 + p[1] ** 2
over = lambda p, q: (lambda n: ((p[0] * q[0] + p[1] * q[1]) / n, (p[1] * q[0] - p[0] * q[1]) / n))(norm(q))
def kept(P): n = len(P); L = [sub(P[(i + 1) % n], P[i]) for i in range(n)]; return [over(L[(i + 1) % n], L[i]) for i in range(n)]     # at corner 1, 2, ..., 0
def walk(p0, p1, K):
    P, l = [p0, p1], sub(p1, p0)
    for z in K: l = mul(z, l); P.append(add(P[-1], l))
    return P
R = random.Random(9); r = lambda: F(R.randint(-60, 60), R.randint(1, 12)); same = moved = spare = gaps = back = third = tries = 0
while tries < 500:
    n = R.randint(4, 14); P = [(r(), r()) for _ in range(n)]
    if len(set(P)) < n: continue
    tries += 1; K = kept(P); W = walk(P[0], P[1], K[:n - 1]); same += W[:n] == P and W[n] == P[0]
    t, m = (r(), r()), (r(), F(R.randint(1, 60), 7)); Q = [add(mul(m, p), t) for p in P]; moved += kept(Q) == K                         # moved, turned, resized
    spare += walk(P[0], P[1], K[:n - 2])[:n] == P                                                                                    # the last two not kept: the rest place every corner
    j = R.randint(1, n - 1); e = (F(99, 101), F(20, 101)); K2 = K[:]; K2[j - 1] = mul(e, K[j - 1]); G = sub(walk(P[0], P[1], K2[:n - 1])[n], P[0])
    gaps += norm(G) == norm(sub(e, (1, 0))) * norm(sub(P[0], P[j]))                                                                   # one misread at corner j
    B = kept(P[::-1]); back += sorted(B) == sorted(over((1, 0), z) for z in K)                                                       # walked the other way
    z = (r(), F(R.randint(1, 60), 7)); K3 = K[:n - 3] + [mul(z, K[n - 3])]; A = walk(P[0], P[1], K3); third += len(A) == n and A[:n - 1] == P[:n - 1] and A[n - 1] != P[n - 1]
print("500 outlines of 4 to 14 corners, their corners at random fractions; every comparison exact")
print("had back from the first side and what was kept, and home again:", same)
print("moved, turned and resized, the same is kept:", moved)
print("the last two corners' not kept, every corner still in its place, so n - 2 pairs, 2n - 4 fractions, are enough:", spare)
print("the last three not kept, the last corner may be anywhere, and still it closes:", third)
print("one corner misread by a turn of about 11.4 degrees: the gap is what that turn takes the way from the corner to the start through:", gaps)
print("walked back, the same pairs turned over, z to 1/z:", back)
