"""CHN run 4: draw's shape library again, run 3's set-up faults removed (plans/chn-plan.md, "Run 4").
Usage: python3 runs/chn/chn4.py /tmp/lib.json   (the dump as in run 3)"""
import sys, json, math
import numpy as np
from matplotlib.path import Path

L = json.load(open(sys.argv[1])); rng = np.random.default_rng(20261202)

def inside(loops, X):
    ins = np.zeros(len(X), bool)
    for P in loops: ins ^= Path(P, closed=False).contains_points(X)
    return ins

def seg_dist(c, A, B):
    d = B - A; t = np.clip(((c - A) * d).sum(1) / np.maximum((d * d).sum(1), 1e-300), 0, 1)
    return np.linalg.norm(A + t[:, None] * d - c, axis=1)

def pairs(P):
    a = np.roll(P, -1, 0) - P; c = a[:, 0] + 1j * a[:, 1]; return np.roll(c, -1) / c   # z_k read at pivot k+1

def drop_repeats(P, tol=1e-9):
    l = np.linalg.norm(np.roll(P, -1, 0) - P, axis=1); keep = l > tol * l.max()
    return P[keep], int((~keep).sum())

def rank(P):
    n = len(P); V = P.ravel()
    def f(v):
        z = pairs(v.reshape(-1, 2)); return np.concatenate([z.real, z.imag])
    J = np.zeros((2 * n, 2 * n)); h = 1e-7 * np.abs(V).max()
    for i in range(2 * n):
        e = np.zeros(2 * n); e[i] = h; J[:, i] = (f(V + e) - f(V - e)) / (2 * h)
    sv = np.linalg.svd(J, compute_uv=False); return int(np.sum(sv > 1e-7 * sv[0]))

def simple(P):
    n = len(P); A = P; B = np.roll(P, -1, axis=0)
    def cr(o, p, q): return (p[..., 0] - o[..., 0]) * (q[..., 1] - o[..., 1]) - (p[..., 1] - o[..., 1]) * (q[..., 0] - o[..., 0])
    for i in range(n):
        j = np.arange(n); m = (j != i) & (j != (i + 1) % n) & (j != (i - 1) % n)
        c, d = A[m], B[m]
        if np.any((cr(A[i], B[i], c) * cr(A[i], B[i], d) < 0) & (cr(c, d, A[i]) * cr(c, d, B[i]) < 0)): return False
    return True

def rounds(z):
    """The writer's sum of turns. A walk back (z a negative real) taken as +half and as -half."""
    back = (np.abs(z.imag) <= 1e-12 * np.abs(z)) & (z.real < 0)
    phi = np.angle(z); phi[back] = math.pi; a = phi.sum() / (2 * math.pi)
    phi[back] = -math.pi; b = phi.sum() / (2 * math.pi)
    return int(back.sum()), round(a), round(b)

res = {}; m1 = {}; walk = []; rk_fail = []; m4_err = 0; m4_n = 0; m5 = {'simple_first': [0, 0], 'other': []}
for s in L:
    key = s['key']; loops = []; dropped = 0
    for lp in s['loops']:
        P = np.array(lp, float)
        if len(P) > 1 and np.all(P[0] == P[-1]): P = P[:-1]
        P, d = drop_repeats(P); dropped += d; loops.append(P)
    rinfo = []
    for li, P in enumerate(loops):
        z = pairs(P)
        nb, ra, rb = rounds(z)
        sm = simple(P) if len(P) <= 1100 else None
        rinfo.append((nb, ra, rb, sm))
        if nb: walk.append((key, li, nb, ra, rb, sm))
        if len(P) <= 200 and rank(P) != 2 * len(P) - 4: rk_fail.append((key, li, len(P)))
        if li == 0:
            sq = np.abs(z.real) <= 1e-12 * np.abs(z)
            m1[key] = int(((z.real < 0) & ~sq).sum())
    # M4, M5 on the first loop
    P = loops[0]; n = len(P); z = pairs(P)
    area = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]); sig = np.sign(area)
    allA = np.concatenate(loops); allB = np.concatenate([np.roll(lp, -1, 0) for lp in loops])
    own_start = 0
    idx = np.unique(np.linspace(0, n - 1, min(64, n)).round().astype(int))
    m5bad = 0
    for k in idx:
        c = P[k]; prv = P[k - 1]; nxt = P[(k + 1) % n]
        mask = np.ones(len(allA), bool); mask[k] = False; mask[(k - 1) % n] = False
        r = 0.25 * min(np.linalg.norm(nxt - c), np.linalg.norm(prv - c), seg_dist(c, allA[mask], allB[mask]).min())
        X = c + (lambda rr, th: np.c_[rr * np.cos(th), rr * np.sin(th)])(r * np.sqrt(rng.random(20000)), 2 * np.pi * rng.random(20000))
        share = inside(loops, X).mean()
        u = (prv - c) / np.linalg.norm(prv - c); w = (nxt - c) / np.linalg.norm(nxt - c)
        alpha = math.atan2(w[0] * u[1] - w[1] * u[0], w @ u) % (2 * math.pi)   # run 4b: ccw from the next link's direction to the previous one's (run 4 had it from u to w, my code)
        ang = math.atan2(w[1], w[0]) + alpha / 2; probe = c + np.array([math.cos(ang), math.sin(ang)]) * r * 1e-3
        interior = (alpha if inside(loops, probe[None])[0] else 2 * math.pi - alpha) / (2 * math.pi)
        m4_err = max(m4_err, abs(share - interior)); m4_n += 1
        phi = np.angle(z[(k - 1) % n])                     # the turn read at pivot k, from the pair (the writer's angle)
        pred = 0.5 - sig * phi / (2 * math.pi)
        if abs(pred - interior) > 1e-9: m5bad += 1
    if rinfo[0][3]: m5['simple_first'][0] += len(idx); m5['simple_first'][1] += m5bad
    if m5bad: m5['other'].append((key, m5bad, len(idx), rinfo[0][3]))
    res[key] = dict(dropped=dropped, m1=m1[key], rounds=[(a, b, c) for a, b, c, _ in rinfo][:6])
    print(f"{key:12s} dropped {dropped} M1 {m1[key]:3d} rounds {[(a, b, c) for a, b, c, _ in rinfo][:4]} M5 off {m5bad}/{len(idx)}", flush=True)

print('M2 walk-backs (shape, loop, count, +half, -half, simple):', walk)
print('M3 rank failures (loops <= 200):', rk_fail)
print(f'M4 worst |share - inside angle/2pi| over {m4_n} pivots: {m4_err:.4f}')
print('M5 simple first loops (pivots, off):', m5['simple_first'], ' shapes with any off:', m5['other'])
json.dump(res, open('runs/chn/chn-run4.json', 'w'))
