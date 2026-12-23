"""How one capacity K stands to a vantage's reads in space. Three members a, b, c, drawn as directions in the wedge
(a, b, c >= 0), evenly weighted. Home is a; a read is a against one place across. Exact, in symbols or fractions, but
for the draws in parts 3, 4 and 5 (seed 11). An act = read, keep one slot, lay the kept slot over the whole again."""
from fractions import Fraction as Fr
from math import atan, log2, log, pi, sqrt, tan
import numpy as np
import sympy as sp
rng = np.random.default_rng(11)

print('1. ONE READ HAS ALL OF K AND THE WHOLE WEDGE')
f, z, j, K = sp.symbols('f z j K', positive=True)
w = sp.integrate(sp.integrate(1, (f, j*sp.pi/2/K, (j+1)*sp.pi/2/K)), (z, 0, 1)) / (sp.pi/2)
print('   slot j of the a-b read, c left free (evenly in angle and height): share', sp.simplify(w), 'of the wedge, for every j')

print('2. TWO READS HELD AT ONCE, K1 slots toward b and K1 toward c')
def cells(k):
    e = [tan(i*pi/2/k) for i in range(k)] + [1e300]
    F = lambda s, t: 2/pi*atan(s/sqrt((1+s*s)/(t*t)+1)) if s < 1e200 and t > 0 else (0 if t == 0 else 2/pi*atan(t) if t < 1e200 else 1)
    G = np.array([[F(s, t) for t in e] for s in e])
    return np.diff(np.diff(G, axis=0), axis=1)
print('   the near square, nearer than one thumb both ways:', round(cells(2)[0, 0], 12), '(1/3, not 1/4)')
for k in (2, 4, 8, 16, 64, 256):
    P = cells(k); q = P[P > 1e-18]
    print(f'   {k:3d} x {k:<3d} = {k*k:5d} slots: {-(q*np.log2(q)).sum():8.4f} bits held of {2*log2(k):4.0f}; lost {2*log2(k)+(q*np.log2(q)).sum():.4f};'
          f' largest cell {P.max()*k*k:.2f}, smallest {P.min()*k*k:.3f} of an even one')
print('   the loss tends to (ln 8pi - 3)/ln 2 =', round((log(8*pi)-3)/log(2), 6))

print('3. ONE READ AN ACT, ALL OF K EACH TIME, THE ACROSS CHANGED FROM ACT TO ACT')
def act(v, i, k):                       # home column 0, across column i; returns slot and the next place
    ph = np.arctan2(v[:, i], v[:, 0])*2/pi*k; s = np.minimum(ph.astype(int), k-1); r = np.hypot(v[:, 0], v[:, i])
    u = v.copy(); u[:, 0] = r*np.cos((ph-s)*pi/2); u[:, i] = r*np.sin((ph-s)*pi/2); return s, u
N = 2_000_000
v0 = np.abs(rng.normal(size=(N, 3))); v0 /= np.linalg.norm(v0, axis=1)[:, None]
for name, order, k in (('b, c, b, c, ...', (1, 2)*5, 2), ('b, b, c, b, c, c, b, b, c, c', (1, 1, 2, 1, 2, 2, 1, 1, 2, 2), 2), ('b, c, b, K = 7', (1, 2, 1), 7)):
    v = v0; w = np.zeros(N, int)
    for i in order: s, v = act(v, i, k); w = w*k + s
    n = np.bincount(w, minlength=k**len(order)); m = len(n); x = ((n-N/m)**2/(N/m)).sum()
    print(f'   {name}: {m} records, chi2 {x:.0f} on {m-1} (sd {sqrt(2*(m-1)):.0f})')
s1, _ = act(v0, 1, 2); s2, _ = act(v0, 2, 2)
print('   the same two bits with no handover between: both near', round(np.mean((s1 == 0) & (s2 == 0)), 4), '; with it:',
      round(np.mean((s1 == 0) & (act(act(v0, 1, 2)[1], 2, 2)[0] == 0)), 4))

print('4. DO THE ACTS PLACE A DIRECTION? widest angle across the directions sharing one record, in degrees')
def back(u, i, s, k):
    r = np.hypot(u[:, 0], u[:, i]); p = (np.arctan2(u[:, i], u[:, 0])*2/pi + s)/k*pi/2
    o = u.copy(); o[:, 0] = r*np.cos(p); o[:, i] = r*np.sin(p); return o
g = np.abs(rng.normal(size=(400, 3))); g = np.vstack([g, np.eye(3), np.abs(np.eye(3)-1)]); g /= np.linalg.norm(g, axis=1)[:, None]
for name, order in (('always b', (1,)), ('b and c in turn', (1, 2))):
    out = []
    for n in (4, 8, 16, 32):
        d = []
        for x in v0[:200]:
            v = x[None]; rec = []
            for m in range(n): i = order[m % len(order)]; s, v = act(v, i, 2); rec.append((i, s[0]))
            u = g
            for i, s in reversed(rec): u = back(u, i, s, 2)
            d.append(np.degrees(2*np.arcsin(min(1, max(np.linalg.norm(u-y, axis=1).max() for y in u[::12])/2))))
        out.append(f'{n} acts {np.median(d):.4g} (worst {max(d):.3g})')
    print(f'   {name}: ' + '; '.join(out))

print('5. NO ROOT: held as squares A = a^2, ..., an act is A, B, C -> (A-B)^2, 4AB, C(A+B), the first two changed over past the nexus')
A, B, C = sp.symbols('A B C', positive=True)
print('   the third share of the whole is unmoved:', sp.simplify(C*(A+B)/((A-B)**2+4*A*B+C*(A+B)) - C/(A+B+C)) == 0)
bad = 0; T = 300
for x in rng.integers(1, 1000, size=(T, 3)):
    X = [Fr(int(q))**2 for q in x]; v = x[None].astype(float)
    for m in range(12):
        i = (1, 2)[m % 2]; o = 3-i; P, Q, R = X[0], X[i], X[o]; bit = int(Q >= P); s, v = act(v, i, 2); bad += bit != s[0]
        big, small = (P-Q)**2, 4*P*Q; X[0], X[i], X[o] = (small, big, R*(P+Q)) if bit else (big, small, R*(P+Q))
        if X[0] == 0 or P == Q: break
        S = sum(X); X = [q/S for q in X]
print(f'   {T} directions with whole-number parts, twelve acts each, bits in fractions against floats: {bad} differ')
