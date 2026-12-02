"""CHN run 3: draw's shape library as chains of pivots (plans/chn-plan.md, "Run 3").
Usage: node runs/chn/library-dump.mjs ../draw/draw.html > /tmp/lib.json; python3 runs/chn/chn3.py /tmp/lib.json"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(__file__))
from fractions import Fraction as F
import numpy as np
from matplotlib.path import Path
from chn import sub, add, mul, n2, div, ONE, ZERO, TALLY

L = json.load(open(sys.argv[1]))
rng = np.random.default_rng(20261202)

def clean(loop):
    """Drop a repeated last point equal to the first; report zero links."""
    P = [(F(x), F(y)) for x, y in loop]
    if len(P) > 1 and P[0] == P[-1]: P = P[:-1]
    zero = sum(1 for k in range(len(P)) if P[k] == P[(k + 1) % len(P)])
    return P, zero

def chain_exact(P):
    n = len(P); a = [sub(P[(k + 1) % n], P[k]) for k in range(n)]
    z = [div(a[(k + 1) % n], a[k]) for k in range(n)]
    return a, z

def rounds(z):
    d = ONE; c = 0
    for zz in z:
        nd = mul(d, zz)
        if zz[1] > 0 and d[1] < 0 and nd[1] >= 0: c += 1
        if zz[1] < 0 and d[1] >= 0 and nd[1] < 0: c -= 1
        d = nd
    return c

def rank(Pf):
    n = len(Pf); V = Pf.ravel()
    def f(v):
        Q = v.reshape(-1, 2); c = Q[:, 0] + 1j * Q[:, 1]; Lk = np.roll(c, -1) - c; zz = np.roll(Lk, -1) / Lk
        return np.concatenate([zz.real, zz.imag])
    J = np.zeros((2 * n, 2 * n)); h = 1e-7 * np.abs(V).max()
    for i in range(2 * n):
        e = np.zeros(2 * n); e[i] = h; J[:, i] = (f(V + e) - f(V - e)) / (2 * h)
    sv = np.linalg.svd(J, compute_uv=False); return int(np.sum(sv > 1e-7 * sv[0]))

def simple(Pf):
    n = len(Pf)
    A = Pf; B = np.roll(Pf, -1, axis=0)
    for i in range(n):
        a, b = A[i], B[i]
        j = np.arange(n)
        mask = (j != i) & (j != (i + 1) % n) & (j != (i - 1) % n)
        c, d = A[mask], B[mask]
        def cr(o, p, q): return (p[..., 0] - o[..., 0]) * (q[..., 1] - o[..., 1]) - (p[..., 1] - o[..., 1]) * (q[..., 0] - o[..., 0])
        d1 = cr(a, b, c); d2 = cr(a, b, d); d3 = cr(c, d, a); d4 = cr(c, d, b)
        if np.any((d1 * d2 < 0) & (d3 * d4 < 0)): return False
    return True

def inside(loops_f, X):
    ins = np.zeros(len(X), bool)
    for Pf in loops_f: ins ^= Path(Pf, closed=False).contains_points(X)
    return ins

def seg_dist(c, A, B):
    d = B - A; t = np.clip(((c - A) * d).sum(1) / np.maximum((d * d).sum(1), 1e-300), 0, 1)
    return np.linalg.norm(A + t[:, None] * d - c, axis=1)

def l5(loops_f):
    P = loops_f[0]; n = len(P); out = []
    allA = np.concatenate([lp for lp in loops_f]); allB = np.concatenate([np.roll(lp, -1, axis=0) for lp in loops_f])
    owner = np.concatenate([[(li, k) for k in range(len(lp))] for li, lp in enumerate(loops_f)])
    idx = np.unique(np.linspace(0, n - 1, min(64, n)).round().astype(int))
    for k in idx:
        c = P[k]; prv = P[k - 1]; nxt = P[(k + 1) % n]; r = np.linalg.norm(nxt - c)
        own = ((owner[:, 0] == 0) & ((owner[:, 1] == k) | (owner[:, 1] == (k - 1) % n)))
        dist = seg_dist(c, allA[~own], allB[~own])
        qual = bool(np.all(dist > r * (1 + 1e-9)))
        m = 40000; rr = r * np.sqrt(rng.random(m)); th = 2 * np.pi * rng.random(m)
        X = c + np.c_[rr * np.cos(th), rr * np.sin(th)]
        share = inside(loops_f, X).mean()
        u = (prv - c) / np.linalg.norm(prv - c); w = (nxt - c) / np.linalg.norm(nxt - c)
        alpha = math.atan2(u[0] * w[1] - u[1] * w[0], u @ w) % (2 * math.pi)   # the writer's angle, from next to previous, ccw
        bis = np.array([math.cos(math.atan2(w[1], w[0]) + alpha / 2), math.sin(math.atan2(w[1], w[0]) + alpha / 2)])
        probe = c + bis * r * 1e-6
        interior = alpha if inside(loops_f, probe[None, :])[0] else 2 * math.pi - alpha
        out.append((int(k), qual, share, interior / (2 * math.pi)))
    return out

def l6(loops_f):
    P = loops_f[0]; n = len(P); A, B = P, np.roll(P, -1, axis=0); Lk = np.linalg.norm(B - A, axis=1); per = Lk.sum()
    m = 4000; d = (np.arange(m) + 0.5) / m * per; cum = np.concatenate([[0], np.cumsum(Lk)])
    i0 = np.clip(np.searchsorted(cum, d, side='right') - 1, 0, n - 1); tt = (d - cum[i0]) / Lk[i0]; S = A[i0] + (B[i0] - A[i0]) * tt[:, None]
    allA = np.concatenate(loops_f); allB = np.concatenate([np.roll(lp, -1, axis=0) for lp in loops_f])
    lo, hi = P.min(0), P.max(0); best = 0.0
    G = [lo + (hi - lo) * np.array([(gx + 0.5) / 20, (gy + 0.5) / 20]) for gx in range(20) for gy in range(20)]
    G = np.array(G); G = G[inside(loops_f, G)]
    for p in G:
        q = S + (p - S) * 1e-7; r = q - p; seen = np.ones(m, bool)
        for s in range(0, len(allA), 2048):
            a = allA[s:s + 2048]; e = allB[s:s + 2048] - a
            den = r[:, None, 0] * e[None, :, 1] - r[:, None, 1] * e[None, :, 0]; w = a[None, :, :] - p
            with np.errstate(divide='ignore', invalid='ignore'):
                t = (w[..., 0] * e[None, :, 1] - w[..., 1] * e[None, :, 0]) / den
                u = (w[..., 0] * r[:, None, 1] - w[..., 1] * r[:, None, 0]) / den
            seen &= ~np.any((np.abs(den) > 1e-14) & (t > 1e-9) & (t < 1 - 1e-9) & (u > 1e-9) & (u < 1 - 1e-9), axis=1)
            if not seen.any(): break
        best = max(best, seen.mean())
        if best >= 0.9999: break
    return best, len(G)

res = {}
for s in L:
    key = s['key']; loops = []; zeros = 0; ok1 = True; rnd = []; neg0 = 0; rk = []; simp = []
    for lp in s['loops']:
        P, zero = clean(lp); zeros += zero
        if zero:
            P = [p for k, p in enumerate(P) if p != P[(k + 1) % len(P)]]
        Pf = np.array([[float(x), float(y)] for x, y in P]); loops.append(Pf)
        a, z = chain_exact(P); n = len(P)
        prod = ONE
        for zz in z: prod = mul(prod, zz)
        Q = [ZERO]; ak = a[0]
        for k in range(n):
            Q.append(add(Q[-1], ak))
            if k < n - 1: ak = mul(ak, z[k])
        orig = [sub(p, P[0]) for p in P]
        ok1 &= (prod == ONE) and Q[:n] == orig and Q[n] == ZERO and all(isinstance(v, F) for zz in z for v in zz)
        sm = simple(Pf) if n <= 1100 else None
        simp.append(sm); rnd.append(rounds(z))
        if len(rnd) == 1: neg0 = sum(1 for zz in z if zz[0] < 0)
        if n <= 200: rk.append(rank(Pf) == 2 * n - 4)
    r5 = l5(loops); r6 = l6(loops)
    res[key] = dict(round=s['round'], loops=len(loops), n0=len(loops[0]), zeros=zeros, L1=ok1, L2=(all(rk) if rk else None),
                    rk_checked=len(rk), rounds=rnd[:6], simple=simp[:6], neg0=neg0,
                    L5=r5, L6=r6[0], L6grid=r6[1])
    q = [x for x in r5 if x[1]]; err = max([abs(x[2] - x[3]) for x in q], default=float('nan'))
    print(f"{key:12s} loops {len(loops):3d} n0 {len(loops[0]):5d} zeros {zeros} L1 {ok1} L2 {res[key]['L2']} rounds {rnd[:4]} simple {simp[:4]} "
          f"neg0 {neg0:3d} L5 {len(q)}/{len(r5)} maxerr {err:.4f} L6 {r6[0]*100:.1f}%", flush=True)
json.dump(res, open(os.path.join(os.path.dirname(__file__), 'chn-run3.json'), 'w'))
print('tally', TALLY)
