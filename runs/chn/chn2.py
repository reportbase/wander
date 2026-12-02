"""CHN run 2: a star (plans/chn-plan.md, "Run 2"). Usage: python3 runs/chn/chn2.py"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from fractions import Fraction as F
import numpy as np
from chn import sub, add, mul, n2, div, ONE, ZERO, links, chain, rebuild, simple, TALLY

def on_circle(r, deg):
    if deg % 360 == 180: return (F(-r), F(0))
    d = ((deg + 180) % 360) - 180
    t = F(round(math.tan(math.radians(d) / 2) * 1000), 1000)      # the half-slope, rounded: the writer's choice of points
    return (F(r) * (1 - t * t) / (1 + t * t), F(r) * 2 * t / (1 + t * t))

STAR = [on_circle(3 if j % 2 == 0 else 1, 36 * j) for j in range(10)]          # even j tips, odd j notches
PENTA_PTS = [on_circle(3, 72 * j) for j in range(5)]
PENTA = [PENTA_PTS[i] for i in (0, 2, 4, 1, 3)]

def rounds(z):
    """Times the link's direction crosses the first link's, from signs alone."""
    d = ONE; c = 0
    for zz in z:
        nd = mul(d, zz)
        if zz[1] > 0 and d[1] < 0 and nd[1] >= 0: c += 1
        if zz[1] < 0 and d[1] >= 0 and nd[1] < 0: c -= 1
        d = nd
    return c

def rank_of(P):
    n = len(P); V = np.array([[float(p[0]), float(p[1])] for p in P]).ravel()
    def f(v):
        Q = v.reshape(-1, 2); c = Q[:, 0] + 1j * Q[:, 1]; L = np.roll(c, -1) - c; zz = np.roll(L, -1) / L
        return np.concatenate([zz.real, zz.imag])
    J = np.zeros((2 * n, 2 * n)); h = 1e-6
    for i in range(2 * n):
        e = np.zeros(2 * n); e[i] = h; J[:, i] = (f(V + e) - f(V - e)) / (2 * h)
    sv = np.linalg.svd(J, compute_uv=False); return int(np.sum(sv > 1e-6 * sv[0]))

def s1_s3():
    for name, P in (('star', STAR), ('pentagram', PENTA)):
        n = len(P); z = chain(P); a = links(P)
        # z[k] is the read at pivot P[k+1]
        at = {(k + 1) % n: z[k] for k in range(n)}
        print(f'{name}: n {n}, simple {simple(P)}')
        for j in range(n):
            x, y = at[j]; kind = ('tip' if j % 2 == 0 else 'notch') if name == 'star' else 'point'
            print(f'   pivot {j} ({kind}): x {float(x):+.4f}, y {float(y):+.4f}, slope y/x {float(y / x):+.4f}')
        if name == 'star':
            tips = [at[j] for j in range(0, n, 2)]; notch = [at[j] for j in range(1, n, 2)]
            print(f'  S1 x<0 at every tip {all(t[0] < 0 for t in tips)}; x>0 at every notch {all(t[0] > 0 for t in notch)}; '
                  f'y of opposite sign {all(t[1] * m[1] < 0 for t in tips for m in notch)}')
        else:
            print(f'  S1 x<0 at every pivot {all(zz[0] < 0 for zz in z)}')
        prod = ONE
        for zz in z: prod = mul(prod, zz)
        s, term = ONE, ONE
        for k in range(n - 1): term = mul(term, z[k]); s = add(s, term)
        Q = rebuild(z); orig = [div(sub(p, P[0]), a[0]) for p in P]
        print(f'  S2 fractions only {all(isinstance(v, F) for zz in z for v in zz)}, tally {TALLY}; prod z = 1 {prod == ONE}; '
              f'closure sum 0 {s == ZERO}; rank {rank_of(P)} (2n-4 = {2 * n - 4}); rebuilt exactly {Q[:n] == orig and Q[n] == ZERO}')
        print(f'  S3 rounds counted along the chain: {rounds(z)}')

def fl(P): return np.array([[float(p[0]), float(p[1])] for p in P])
def inside_mask(P, X):
    n = len(P); c = np.zeros(len(X), bool)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        if a[1] == b[1]: continue
        cond = ((a[1] > X[:, 1]) != (b[1] > X[:, 1])) & (X[:, 0] < a[0] + (X[:, 1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]))
        c ^= cond
    return c

def s4():
    rng = np.random.default_rng(20261202)
    sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1.]])
    for name, P in (('square', sq), ('star', fl(STAR))):
        n = len(P); shares = []
        for k in range(n):
            r = np.linalg.norm(P[(k + 1) % n] - P[k]); m = 200000
            rr = r * np.sqrt(rng.random(m)); th = 2 * np.pi * rng.random(m)
            X = P[k] + np.c_[rr * np.cos(th), rr * np.sin(th)]
            shares.append(inside_mask(P, X).mean())
        if name == 'square': print(f'S4 square: share of each one-thumb disc inside {[f"{s * 100:.1f}%" for s in shares]}')
        else:
            print(f'S4 star tips: {[f"{shares[j] * 100:.1f}%" for j in range(0, n, 2)]}')
            print(f'   star notches: {[f"{shares[j] * 100:.1f}%" for j in range(1, n, 2)]}')
            R = np.array([np.linalg.norm(P[(k + 1) % n] - P[k]) for k in range(n)])
            lo, hi = (P - R.max()).min(0), (P + R.max()).max(0); m = 2000000
            X = lo + (hi - lo) * rng.random((m, 2)); box = np.prod(hi - lo)
            ins = inside_mask(P, X); cov = np.zeros(m, bool)
            for k in range(n): cov |= np.linalg.norm(X - P[k], axis=1) <= R[k]
            A = ins.mean() * box
            print(f'   star area {A:.3f}; interior covered by the union of discs {(cov & ins).sum() / ins.sum() * 100:.2f}%; '
                  f'union outside the star {(cov & ~ins).mean() * box:.2f} = {(cov & ~ins).sum() / ins.sum():.2f} x the star')

def s5():
    P = fl(STAR); n = len(P); A, B = P, np.roll(P, -1, axis=0); L = np.linalg.norm(B - A, axis=1); per = L.sum()
    m = 2000; d = (np.arange(m) + 0.5) / m * per; cum = np.concatenate([[0], np.cumsum(L)])
    idx = np.searchsorted(cum, d, side='right') - 1; tt = (d - cum[idx]) / L[idx]; S = A[idx] + (B[idx] - A[idx]) * tt[:, None]
    lo, hi = P.min(0), P.max(0); best = (0, None)
    for gx in range(20):
        for gy in range(20):
            p = lo + (hi - lo) * np.array([(gx + 0.5) / 20, (gy + 0.5) / 20])
            if not inside_mask(P, p[None, :])[0]: continue
            q = S + (p - S) * 1e-7; r = q - p; seen = np.ones(m, bool)
            for i in range(n):
                e = B[i] - A[i]; den = r[:, 0] * e[1] - r[:, 1] * e[0]; w = A[i] - p
                with np.errstate(divide='ignore', invalid='ignore'):
                    t = (w[0] * e[1] - w[1] * e[0]) / den; u = (w[0] * r[:, 1] - w[1] * r[:, 0]) / den
                seen &= ~((np.abs(den) > 1e-14) & (t > 1e-9) & (t < 1 - 1e-9) & (u > 1e-9) & (u < 1 - 1e-9))
            if seen.mean() > best[0]: best = (seen.mean(), tuple(np.round(p, 3)))
    print(f'S5 star: best single pivot sees {best[0] * 100:.1f}% of the boundary (at {best[1]})')

def s6():
    def count(P, eps=1e-12):
        n = len(P); out = []
        for j in range(n):
            d = P[(j + 1) % n] - P[j]; al = [(P[i] - P[j]) @ d for i in range(n) if i != j]
            out.append((sum(1 for v in al if v > eps), sum(1 for v in al if abs(v) <= eps), sum(1 for v in al if v < -eps)))
        return out
    # exact identity on the star: previous pivot in front iff x<0
    n = len(STAR); z = chain(STAR); a = links(STAR); ok = True
    for k in range(n):
        prev = sub(STAR[k], STAR[(k + 1) % n]); nxt = a[(k + 1) % n]
        ok &= ((prev[0] * nxt[0] + prev[1] * nxt[1]) > 0) == (z[k][0] < 0)
    print(f'S6 previous pivot in front exactly when x<0 (star, exact): {ok}')
    c = count(fl(STAR))
    print(f'   star tips (front, on the edge, behind): {[c[j] for j in range(0, n, 2)]}')
    print(f'   star notches: {[c[j] for j in range(1, n, 2)]}')
    tri = np.array([[0, 0], [1, 0], [0.5, math.sqrt(3) / 2]]); sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1.]])
    hexa = np.array([[math.cos(math.pi * k / 3), math.sin(math.pi * k / 3)] for k in range(6)])
    for nm, P in (('triangle', tri), ('square', sq), ('hexagon', hexa), ('pentagram', fl(PENTA))): print(f'   {nm}: {count(P, 1e-9)}')

def s7():
    for w in (F(1), F(1, 10), F(1, 100), F(1, 1000)):
        P = [(F(-1), F(0)), (F(0), F(0)), (F(-1), w)]; x, y = chain(P)[0]
        print(f'S7 needle w {w}: tip pair [{float(x):+.8f} : {float(y):+.8f}], slope {float(y / x):+.6f}, x+1 = {float(x + 1):.2e}')
    print(f'   straight on: pair [1 : 0], slope 0; tally {TALLY}')

if __name__ == '__main__':
    s1_s3(); s4(); s5(); s6(); s7()
