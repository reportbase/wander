"""What the next read is, after a place is kept (plans/next-read.md). Exact where it says so; the rest is floats.
A read carried on until it comes home has m = 2K places. Places of the pair are angles on a ring of round pi here,
which is a writer's bookkeeping for the check and no part of any read."""
import math
import numpy as np, sympy as sp

print("1. The two ends of a kept slot, read as a pair by mixture")
t, th = sp.symbols('t theta', positive=True)
# the place e1 + t e2, e1 and e2 theta apart: its part of the even weight
x, y = 1 + t*sp.cos(th), t*sp.sin(th)
dens = sp.simplify((x*sp.diff(y, t) - y*sp.diff(x, t))/(x**2 + y**2))
print("   even weight per dt is sin(theta)/(1 + 2cos(theta) t + t^2):",
      sp.simplify(dens - sp.sin(th)/(1 + 2*sp.cos(th)*t + t**2)) == 0)
for K in (1, 2, 3, 4, 8, 64):
    a = 2*math.cos(math.pi/2/K); J = 1 - (math.sin(math.pi/2/K)/(math.pi/2/K))**2
    print(f"   K = {K:3d}: alpha = {a:.6f}   2 - alpha = {2-a:.6f}   (2 - alpha)/J = {(2-a)/J:.4f}")

print("2. The handover on a slot against mixture of its ends, K = 2 (exact)")
s = sp.symbols('s', positive=True)
r2 = sp.sqrt(2)
p = lambda tt: (tt/r2)/(1 + tt/r2)            # ratio b/a of e1 + t e2, e2 the nexus
for tt in (sp.Rational(1, 2), 1, 2):
    v = sp.radsimp(sp.simplify(2*p(tt)/(1 - p(tt)**2)))
    print(f"   t = {tt}: handed on as {v} = {float(v):.4f}")

print("3. A pair alone, home moved anywhere on its ring, K kept: how many parts can a kept slot be cut in?")
rng = np.random.default_rng(1); worst = {}
for K in (2, 3, 4, 8, 32):
    w = math.pi/2/K; best = 0; mx = 0
    for h in rng.uniform(0, math.pi, 20000):
        e = (h + w*np.arange(-4*K, 4*K)); c = e[(e > 1e-12) & (e < w - 1e-12)]
        q = np.diff(np.concatenate(([0], c, [w])))/w; mx = max(mx, len(q)); best = max(best, -(q*np.log2(q)).sum())
    print(f"   K = {K:2d}: at most {mx} parts, at most {best:.4f} bit; the handover's {math.log2(K):.0f}" if K != 3 else
          f"   K = {K:2d}: at most {mx} parts, at most {best:.4f} bit; the handover's {math.log2(K):.4f}")

print("4. With a third: the read's axis near the kept place, e off the pair's ring; m wedges about it, a small slot of width 1")
def ent(cuts):
    c = np.sort(cuts[(cuts > -.5) & (cuts < .5)]); q = np.diff(np.concatenate(([-.5], c, [.5])))
    if len(c) == len(cuts) and len(c) > 0: q = np.concatenate(([q[0] + q[-1]], q[1:-1]))   # the outer two are one wedge
    q = q[q > 0]; return -(q*np.log2(q)).sum()
for m in (2, 4, 6, 8, 16, 64, 256, 1024):
    b = (-1,)
    for e in np.geomspace(.02, 3, 400):
        for ph in np.linspace(0, 1, 9)[:-1]:
            with np.errstate(all='ignore'): c = e*np.tan(math.pi*((np.arange(m) + ph)/m - .5))
            b = max(b, (ent(c), e, ph))
    print(f"   K = {m//2:3d}, m = {m:4d}: {b[0]:.4f} bits (the handover by K {math.log2(m/2):.4f}, by 2K {math.log2(m):.4f}), short of the last by {math.log2(m)-b[0]:.4f}  (e = {b[1]:.3f})")
from scipy.optimize import minimize_scalar
def D(e):
    xs = (np.arange(200000) + .5)/200000 - .5
    return np.log2(math.pi*(e*e + xs*xs)/e).mean()
o = minimize_scalar(D, bounds=(.05, 2), method='bounded'); print(f"   K without end: short by {o.fun:.4f} at e = {o.x:.4f}")

print("5. The same with real turns, cycle after cycle, the thing anywhere on the pair's ring; any axis allowed")
def cell_cuts(axis, home, m, lo, hi):
    """angles in (lo,hi) on the ring z = 0 where the m planes about axis fall"""
    u = home - axis*(home@axis); u /= np.linalg.norm(u); v = np.cross(axis, u); out = []
    for j in range(m):
        n = -math.sin(math.pi*j/m)*u + math.cos(math.pi*j/m)*v
        a = math.atan2(-n[0], n[1]) % math.pi
        for k in (-1, 0, 1):
            if lo < a + k*math.pi < hi: out.append(a + k*math.pi)
    return np.sort(np.array(out)), u, v
for K in (2, 4, 8):
    m = 2*K; bits = []; e0 = {4: .25, 8: .2, 16: .2}[m]
    for trial in range(300):
        q = rng.uniform(0, math.pi); lo, hi = 0., math.pi
        c = [math.pi*j/m for j in range(1, m)]; i = np.searchsorted(c, q); ed = [0.]+c+[math.pi]; lo, hi = ed[i], ed[i+1]
        for act in range(6):
            mid, w = (lo+hi)/2, hi-lo; off = e0*w
            ax = np.array([math.cos(mid)*math.cos(off), math.sin(mid)*math.cos(off), math.sin(off)])
            hm = np.array([-math.sin(mid), math.cos(mid), 0.])
            cu, u, v = cell_cuts(ax, np.cross(ax, hm), m, lo, hi)
            ed = np.concatenate(([lo], cu, [hi])); i = np.searchsorted(cu, q); lo, hi = ed[i], ed[i+1]
        bits.append((math.log2(math.pi/m/(hi-lo)))/6)
    print(f"   K = {K}: {np.mean(bits):.3f} bits an act over 6 acts, m = {m}, log2 m = {math.log2(m):.0f}; a pair alone has at most 1")

print("6. Only the K steps about two members: do they bring a home near any place?")
def rot(ax, a):
    c, s_ = math.cos(a), math.sin(a)
    return np.array([[c, -s_, 0], [s_, c, 0], [0, 0, 1]]) if ax == 2 else np.array([[1, 0, 0], [0, c, -s_], [0, s_, c]])
for K in (2, 3, 4):
    A = [rot(2, math.pi/2/K), rot(0, math.pi/2/K)]; gens = A + [g_.T for g_ in A]
    seen = {}; front = [np.eye(3)]; seen[tuple(np.round(np.eye(3).ravel(), 6))] = 0; row = []
    for L in range(1, 13):
        new = []
        for M in front:
            for G in gens:
                N = M@G; k = tuple(np.round(N.ravel(), 6) + 0.)
                if k not in seen: seen[k] = L; new.append(N)
        front = new
        if len(seen) > 400000: break
        if L % 3 == 0 or L == 12:
            ks = np.array([np.array(k_).reshape(3, 3)[:, 2] for k_ in seen]);
            pts = rng.normal(size=(400, 3)); pts /= np.linalg.norm(pts, axis=1)[:, None]
            far = np.arccos(np.clip(np.abs(pts@ks.T).max(1), -1, 1)).max()
            row.append(f"{L} steps: {len(seen)} turns, no place farther than {math.degrees(far):.2f} deg from an axis")
    print(f"   K = {K}: " + "; ".join(row))

print("7. K = 2 loses nothing, at any slot (exact): the lines at the eighth turn meet the ring where tan x = sin d")
bad = 0
for w in np.linspace(.001, math.pi/4, 500):
    d = math.asin(math.tan(w/4)); ax = np.array([math.cos(d), 0, math.sin(d)])
    cu, _, _ = cell_cuts(ax, np.array([0., 1., 0.]), 4, -w/2, w/2)
    bad += len(cu) != 3 or np.abs(np.diff(np.concatenate(([-w/2], cu, [w/2]))) - w/4).max() > 1e-12
print(f"   500 slots, four parts alike to 1e-12: {500 - bad}")
print("8. The pair alone, K = 2, each next home at the kept place's middle, by moves alone")
from fractions import Fraction as F
ok = 0
for q in rng.integers(0, 2**60, 2000):
    q = F(int(q), 2**60); lo, hi = F(0), F(1, 4); q = q/4; w = F(1, 4); good = True   # shares of the whole ring
    for _ in range(30):
        h = (lo + hi)/2; e = [h + j*F(1, 4) for j in range(-4, 5)]; ins = [x for x in e if lo < x < hi]
        good &= ins == [h]; lo, hi = (h, hi) if q >= h else (lo, h)
    ok += good and hi - lo == w/2**30
print(f"   2000 things, 30 reads each, one edge in the kept place every time and 30 bits (fractions): {ok}")
print("9. What keeping is worth: parts of the pair's ring told by n reads of m = 4 places, each place even")
for n in (1, 2, 4, 8, 16):
    cuts = np.unique(np.round(np.concatenate([(math.pi/4*np.arange(4) + math.pi/4*k/n) % math.pi for k in range(n)]), 12))
    q = np.diff(np.concatenate((cuts, [cuts[0] + math.pi])))/math.pi
    print(f"   n = {n:2d}: homes set beforehand, spaced best on the ring {-(q*np.log2(q)).sum():.3f} bits (log2 nm = {math.log2(4*n):.3f}); axis set by the kept place {2*n}, home set by it on the pair's ring {n + 1}")
