"""CHN run 1: a shape as a chain of pivots (plans/chn-plan.md). Usage: python3 runs/chn/chn.py"""
from fractions import Fraction as F
import math, random
import numpy as np
import mpmath as mp

TALLY = {'root': 0, 'trig': 0, 'limit': 0}          # every root, trig call or limit taken in an exact part goes here
def root(x): TALLY['root'] += 1; return math.sqrt(x)

# Gaussian rationals as (re, im)
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def n2(a): return a[0] * a[0] + a[1] * a[1]
def div(a, b): d = n2(b); return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)
ONE, ZERO = (F(1), F(0)), (F(0), F(0))

def links(P): n = len(P); return [sub(P[(k + 1) % n], P[k]) for k in range(n)]
def chain(P): a = links(P); n = len(P); return [div(a[(k + 1) % n], a[k]) for k in range(n)]
def rebuild(z, upto=None):
    """a_0 = 1 at the origin; a_(k+1) = a_k z_k. Returns the pivots Q_0..Q_n (Q_n the end of the last link)."""
    n = len(z); a = ONE; Q = [ZERO]
    for k in range(n):
        Q.append(add(Q[-1], a))
        if k < n - 1: a = mul(a, z[k])
    return Q

U = [(F(0), F(0)), (F(4), F(0)), (F(4), F(4)), (F(5, 2), F(4)), (F(5, 2), F(1)), (F(3, 2), F(1)), (F(3, 2), F(4)), (F(0), F(4))]
SPIRAL = [(F(x), F(y)) for x, y in [(0, 0), (9, 0), (9, 9), (0, 9), (0, 2), (7, 2), (7, 7), (2, 7),
                                     (2, 6), (6, 6), (6, 3), (1, 3), (1, 8), (8, 8), (8, 1), (0, 1)]]
def rough(seed=20261202, n=12):
    rng = random.Random(seed); out = []
    ts = sorted(F(rng.randint(-400, 400), 100) for _ in range(n))        # half-slopes, ordered round
    for t in ts:
        r = F(rng.randint(60, 300), 100); d = 1 + t * t
        out.append((r * (1 - t * t) / d, r * 2 * t / d))
    return out
SHAPES = {'U': U, 'spiral': SPIRAL, 'rough': rough()}

def simple(P):
    n = len(P)
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1: continue
            a, b, c, d = P[i], P[(i + 1) % n], P[j], P[(j + 1) % n]
            if cr(a, b, c) * cr(a, b, d) < 0 and cr(c, d, a) * cr(c, d, b) < 0: return False
    return True

def k1_k4():
    S, C, T = F(7, 3), (F(3, 5), F(4, 5)), (F(11, 7), F(-5, 3))
    for name, P in SHAPES.items():
        n = len(P); z = chain(P); a = links(P)
        allfrac = all(isinstance(v, F) for zz in z for v in zz)
        prod = ONE
        for zz in z: prod = mul(prod, zz)
        s, term = ONE, ONE
        for k in range(n - 1): term = mul(term, z[k]); s = add(s, term)
        # K2 rank
        V = np.array([[float(p[0]), float(p[1])] for p in P]).ravel()
        def f(v):
            Q = v.reshape(-1, 2); c = Q[:, 0] + 1j * Q[:, 1]; L = np.roll(c, -1) - c; zz = np.roll(L, -1) / L
            return np.concatenate([zz.real, zz.imag])
        J = np.zeros((2 * n, 2 * n)); h = 1e-6
        for i in range(2 * n):
            e = np.zeros(2 * n); e[i] = h; J[:, i] = (f(V + e) - f(V - e)) / (2 * h)
        sv = np.linalg.svd(J, compute_uv=False); rank = int(np.sum(sv > 1e-6 * sv[0]))
        # K3
        P2 = [add(mul((S, F(0)), mul(C, p)), T) for p in P]
        z2 = chain(P2); a2 = links(P2)
        same = z2 == z; grew = all(n2(x) == n2(y) * S * S for x, y in zip(a2, a))
        Pm = [(p[0], -p[1]) for p in P]; conj = chain(Pm) == [(zz[0], -zz[1]) for zz in z]
        # K4
        Q = rebuild(z); a0 = a[0]
        orig = [div(sub(p, P[0]), a0) for p in P]
        back = Q[:n] == orig and Q[n] == ZERO
        unit = F(9, 4)                                           # "the first link is 3/2 long": its square given
        lens = [unit * n2(sub(Q[k + 1], Q[k])) for k in range(n)]
        lens_ok = all(l == n2(x) * unit / n2(a0) for l, x in zip(lens, a))
        # K5
        R = [P[(-j) % n] for j in range(n)]; zr = chain(R)
        recip = all(zr[j] == div(ONE, z[(-j - 2) % n]) for j in range(n))
        slopes = [(zz[1] / zz[0]) if zz[0] != 0 else None for zz in z]
        bslopes = [(div(ONE, zz)[1] / div(ONE, zz)[0]) if div(ONE, zz)[0] != 0 else None for zz in z]
        neg = sum(1 for s_, b in zip(slopes, bslopes) if s_ is not None and b == -s_)
        inv = sum(1 for s_, b in zip(slopes, bslopes) if s_ not in (None, 0) and b == 1 / s_)
        fin = sum(1 for s_ in slopes if s_ is not None)
        print(f'{name}: n {n}, simple {simple(P)}')
        print(f'  K1 fractions only: {allfrac}; tally {TALLY}')
        print(f'  K2 prod z = 1: {prod == ONE}; closure sum = 0: {s == ZERO}; rank {rank} (2n-4 = {2 * n - 4}), next sv/first {sv[rank] / sv[0] if rank < 2 * n else None:.1e}')
        print(f'  K3 z unchanged under scale, turn, shift: {same}; |a|^2 x49/9: {grew}; mirror -> conjugate: {conj}')
        print(f'  K4 rebuilt = original up to one similarity: {back}; lengths^2 from one unit: {lens_ok}')
        print(f'  K5 other way round = 1/z reversed: {recip}; backward slope = -s on {neg} of {fin}, = 1/s on {inv}')

def k6():
    mp.mp.dps = 60; out = []
    for n in range(3, 13):
        c, s = mp.cos(2 * mp.pi / n), mp.sin(2 * mp.pi / n)
        def rat(x):
            if abs(x) < mp.mpf(10) ** -50: return True
            r = mp.pslq([x, 1], maxcoeff=10 ** 6, maxsteps=10 ** 5)
            return r is not None
        out.append((n, rat(c) and rat(s)))
    print('K6 regular n-gon, z a pair of fractions:', [n for n, ok in out if ok], '(n = 3..12 tried)')

def k7():
    for name in ('U', 'spiral'):
        P = np.array([[float(p[0]), float(p[1])] for p in SHAPES[name]]); n = len(P)
        A, B = P, np.roll(P, -1, axis=0); L = np.linalg.norm(B - A, axis=1); per = L.sum()
        m = 2000; d = (np.arange(m) + 0.5) / m * per; cum = np.concatenate([[0], np.cumsum(L)])
        idx = np.searchsorted(cum, d, side='right') - 1; tt = (d - cum[idx]) / L[idx]
        S = A[idx] + (B[idx] - A[idx]) * tt[:, None]
        lo, hi = P.min(0), P.max(0); best = (0, None)
        def inside(p):
            c = False
            for i in range(n):
                a, b = A[i], B[i]
                if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]): c = not c
            return c
        for gx in range(20):
            for gy in range(20):
                p = lo + (hi - lo) * np.array([(gx + 0.5) / 20, (gy + 0.5) / 20])
                if not inside(p): continue
                q = S + (p - S) * 1e-7                                  # just inside the boundary point
                r = q - p; seen = np.ones(m, bool)
                for i in range(n):
                    e = B[i] - A[i]
                    den = r[:, 0] * e[1] - r[:, 1] * e[0]
                    w = A[i] - p
                    with np.errstate(divide='ignore', invalid='ignore'):
                        t = (w[0] * e[1] - w[1] * e[0]) / den; u = (w[0] * r[:, 1] - w[1] * r[:, 0]) / den
                    seen &= ~((np.abs(den) > 1e-14) & (t > 1e-9) & (t < 1 - 1e-9) & (u > 1e-9) & (u < 1 - 1e-9))
                fr = seen.mean()
                if fr > best[0]: best = (fr, tuple(np.round(p, 3)))
        print(f'K7 {name}: best single pivot sees {best[0] * 100:.1f}% of the boundary (at {best[1]}); the chain reaches 100% (every vertex rebuilt, K4)')

def k8():
    dl = (F(1, 50), F(1, 75))
    for name, P in SHAPES.items():
        n = len(P); z = chain(P); Q = rebuild(z); ok = True; placed = 0
        for j in range(n - 1):
            z2 = list(z); z2[j] = mul(z[j], add(ONE, dl)); Q2 = rebuild(z2); gap = sub(Q2[n], ZERO)
            pred = mul(dl, sub(Q[0], Q[j + 1])) if True else None
            ok &= gap == pred
            if j == 0:
                same = 0
                for m in range(n - 1):
                    d2 = div(gap, sub(Q[0], Q[m + 1])); z3 = list(z); z3[m] = mul(z[m], add(ONE, d2))
                    same += rebuild(z3)[n] == gap
                placed = same
        print(f'K8 {name}: gap = delta*(P0 - P_(j+1)) at every j: {ok}; pivots that could have made one gap: {placed} of {n - 1}')

def k9():
    R, c = F(5, 2), (F(1), F(-2))
    ts = [F(-3), F(-7, 5), F(-2, 3), F(-1, 4), F(1, 10), F(2, 5), F(9, 10), F(3, 2), F(5, 2), F(6)]
    P = [(c[0] + R * (1 - t * t) / (1 + t * t), c[1] + R * 2 * t / (1 + t * t)) for t in ts]
    z = chain(P); a = links(P); n = len(P)
    def k2(zz, aa): x, y = zz; return 4 * y * y / (n2(aa) * (x * x + y * y) * ((1 + x) ** 2 + y * y))
    kap = [k2(z[k], a[k]) for k in range(n)]
    prod = ONE
    for zz in z: prod = mul(prod, zz)
    left = all(zz[1] > 0 for zz in z)
    Ps = [(p[0] * F(7, 3), p[1] * F(7, 3)) for p in P]; zs = chain(Ps); as_ = links(Ps)
    print(f'K9 circle, 10 uneven rational pivots: Menger kappa^2 = 1/R^2 at every pivot: {all(k == 1 / (R * R) for k in kap)}; '
          f'prod z = 1: {prod == ONE}, every turn the same way: {left} (one round, no 2 pi used); tally {TALLY}')
    print(f'   scaled 7/3: kappa^2*|a|^2 unchanged {all(k2(zs[k], as_[k]) * n2(as_[k]) == kap[k] * n2(a[k]) for k in range(n))}, '
          f'kappa^2 x9/49 {all(k2(zs[k], as_[k]) == kap[k] * F(9, 49) for k in range(n))}')
    per = sum(math.sqrt(float(n2(x))) for x in a) / math.sqrt(float(n2(a[0])))
    print(f'   perimeter in first thumbs {per:.6f} against the circle\'s {2 * math.pi * 2.5 / math.sqrt(float(n2(a[0]))):.6f}')
    A, B = 2.0, 1.0; prev = None; full = float(4 * A * mp.ellipe(1 - (B / A) ** 2))
    for n in (16, 32, 64, 128):
        th = 2 * np.pi * np.arange(n) / n; c_ = A * np.cos(th) + 1j * B * np.sin(th)
        L = np.roll(c_, -1) - c_; zz = np.roll(L, -1) / L
        x, y = zz.real, zz.imag
        kap = 2 * np.abs(y) / (np.abs(L) * np.sqrt(x * x + y * y) * np.sqrt((1 + x) ** 2 + y * y))
        tv = np.roll(th, -1); exact = A * B / (A * A * np.sin(tv) ** 2 + B * B * np.cos(tv) ** 2) ** 1.5
        err = np.max(np.abs(kap / exact - 1)); pr = np.abs(L).sum()
        print(f'   ellipse n {n:4d}: worst curvature error {err:.3e}' + (f', fell by {prev / err:.2f}' if prev else '') +
              f'; chain perimeter {pr:.8f} against {full:.8f} (short by {full - pr:.2e})')
        prev = err

if __name__ == '__main__':
    k1_k4(); k6(); k7(); k8(); k9()
