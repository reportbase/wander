"""GPD run 5, worked out after the run (not predicted): the same 14-bit words, read against the control's own level,
and with the inert primes' lump at angle 0 taken out of both, to see how much of the control's excess over 1 it is."""
import math, os
import numpy as np
from gpd5 import C, LS, XS, curve, cross, CACHE

XMAX = XS[-1]
sieve = np.ones(XMAX + 1, bool); sieve[:2] = False
for i in range(2, int(XMAX**0.5) + 1):
    if sieve[i]: sieve[i*i::i] = False
A, B = [], []
for a in range(2, math.isqrt(XMAX) + 1):
    if a*a >= XMAX: break
    bmax = min(a - 1, math.isqrt(XMAX - a*a))
    b = np.arange(1, bmax + 1, dtype=np.int64); k = sieve[a*a + b*b]
    A.append(np.full(int(k.sum()), a, np.int64)); B.append(b[k])
A = np.concatenate(A); B = np.concatenate(B); NORM = A*A + B*B
ps = np.nonzero(sieve[:math.isqrt(XMAX) + 1])[0]; inert = ps[ps % 4 == 3].astype(np.int64)
W = np.load(os.path.join(CACHE, 'words14.npy')); assert len(W) == len(A)

def hist(w, ni):
    h = (np.bincount(w, minlength=C) + np.bincount(C - 1 - w, minlength=C)).astype(float); h[0] += ni; return h

show = [16384, 4096, 1024, 256, 64]
for X in XS:
    s = NORM <= X; w = W[s]; ni = int((inert*inert <= X).sum())
    P, P0 = curve(hist(w, ni)), curve(hist(w, 0))
    cm, c0 = {L: [] for L in LS}, {L: [] for L in LS}
    for sd in range(50):
        u = np.floor(C * np.random.default_rng(500 + sd).uniform(0, 0.5, len(w))).astype(np.int64)
        a, b = curve(hist(u, ni)), curve(hist(u, 0))
        for L in LS: cm[L].append(a[L]); c0[L].append(b[L])
    rat = {L: P[L] / np.mean(cm[L]) for L in LS}
    rat0 = {L: P0[L] / np.mean(c0[L]) for L in LS}
    print(f'X={X:.0e} inert {ni}, sqrtX {math.sqrt(X):.0f}')
    print('  K       P/ctl   ctl    | no inert: P     ctl    P/ctl')
    for K in show:
        L = C // K
        print(f'  {K:<7d} {rat[L]:.3f}  {np.mean(cm[L]):.3f}  | {P0[L]:.3f}  {np.mean(c0[L]):.3f}  {rat0[L]:.3f}')
    for lv in (0.5, 0.75, 0.9):
        k1, k2 = cross(rat, lv), cross(rat0, lv)
        f = lambda k: f'K {k:.0f} (K/sqrtX {k/math.sqrt(X):.2f})' if k else 'not reached'
        print(f'  P/ctl reaches {lv}: {f(k1)}; without the inert lump: {f(k2)}')
