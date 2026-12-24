"""POB, worked out first: is a found K a point or a band? TEK's rule 'often' (runs/tek/predict.py): K moves by one when
more than a fifth of a block of n acts miss, finer for a whole that missed, coarser for a part. Two pasts, one begun at
each end of the band, are run on at one setting for T blocks; what is left of the band is the distance between them over
the distance between the ends. The chance of a move is the exact binomial tail and the walk is worked exactly.
The short law: a move from K has the chance about exp(-n D(p)), p the chance of a miss at K and
D = q ln(q/p) + (1 - q) ln((1 - q)/(1 - p)), so after T blocks the band has worn in to where n D(p(K)) is about ln T,
and is gone when ln T is past n D(p0), p0 the chance of a miss where the two kinds are equal.
Run: python3 -I runs/pob/predict.py"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tek'))
from predict import A, KW, Q, up, dn, ends
def tail(n, p):                 # chance of more than n/5 misses in n acts
    if p >= 1: return 1.0
    k = n//5; l = n*math.log1p(-p); t = math.exp(l); c = t
    for i in range(1, k+1): t *= (n-i+1)/i*p/(1-p); c += t
    return max(0.0, 1 - c)
def walk(m, s, n, top=240):     # one block of the walk, as a table
    a = A(m); P = np.zeros((top+1, top+1)); P[0, 0] = P[1, 1] = 1
    for K in range(2, top+1):
        U, D = tail(n, min(1, a*KW/K)), tail(n, dn(K, s)); u, d = U*(1-D), D*(1-U)
        u, d = (u if K < top else 0), (d if K > 2 else 0); P[K, K] = 1-u-d
        if K < top: P[K, K+1] = u
        if K > 2: P[K, K-1] = d
    return P
def after(m, s, n, blocks):     # where the two pasts stand after so many blocks
    lo, hi = (round(x) for x in ends(m, s)); P = np.linalg.matrix_power(walk(m, s, n), blocks); k = np.arange(len(P))
    return round(float(P[lo]@k), 1), round(float(P[hi]@k), 1)
def p0(m, s): return math.sqrt(A(m)*KW*2/math.sqrt(math.pi)*s)
def D(p, q=Q): return q*math.log(q/p) + (1-q)*math.log((1-q)/(1-p))
def left(m, s, n, blocks): lo, hi = after(m, s, n, blocks); e = ends(m, s); return round((hi-lo)/(round(e[1])-round(e[0])), 3)
def worn(m, s, n, lnT):         # the short law's edges and what is left of the band
    a = A(m); half = math.sqrt(math.pi)/2; x = lnT/n; lo, hi = ends(m, s)
    if x >= D(p0(m, s)): return 0.0
    u, v = 1e-9, Q
    for _ in range(80): u, v = ((u+v)/2, v) if D((u+v)/2) > x else (u, (u+v)/2)
    return round((u*half/s - a*KW/u)/(hi-lo), 3)
WAIT = [(.002, n, 1000) for n in (25, 50, 100, 200, 400)] + [(s, 100, 1000) for s in (.001, .003, .004)] + [(.002, 100, t) for t in (100, 10000)]
PAIR = [(.001, 10, 1000), (.004, 1000, 1000)]
if __name__ == '__main__':
    print('ends, p0, D(p0), m 4:')
    for s in (.001, .002, .003, .004): print(f'  jitter {s}: {ends(4, s)[0]:.1f} to {ends(4, s)[1]:.1f}; {p0(4, s):.4f}; {D(p0(4, s)):.4f}')
    print('jitter, n, blocks: where the two pasts stand; what is left of the band; the same by the short law; ln T/(n D(p0))')
    for s, n, t in WAIT+PAIR: print(f'  {s} {n:5d} {t:6d}: {after(4, s, n, t)}  {left(4, s, n, t)}  {worn(4, s, n, math.log(t))}  {math.log(t)/n/D(p0(4, s)):.2f}')
    print('16 parts, jitter .002:')
    for n in (30, 600): print(f'  {n:5d}   1000: {after(16, .002, n, 1000)}  {left(16, .002, n, 1000)}  {worn(16, .002, n, math.log(1000))}  {math.log(1000)/n/D(p0(16, .002)):.2f}')
    print('one ln T/n (0.0230), n and T both growing:', {(n, round(math.exp(.023026*n))): left(4, .002, n, round(math.exp(.023026*n))) for n in (100, 200, 400, 800)}, ' short law', worn(4, .002, 100, 2.3026))
