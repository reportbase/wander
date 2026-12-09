"""SHS Y2, Y4: chains of 3D turns picked as float64 Gibbs vectors (components standard-Cauchy / sqrt 3).
held : quaternions (1, g_i) multiplied in float64, rescaled by exact powers of two; M(q) applied to d0; divided once.
angle: theta_i = 2 atan|g_i|, axis g_i/|g_i|, Rodrigues' matrix from cos and sin, matrices multiplied, applied to d0.
ref  : the held route in 80-bit long double (checked against mpmath at 60 digits on chains of 10^3).
d0 is chosen from the reference so the chain ends in a bin of |s| = sqrt(s1^2 + s2^2)."""
import sys, time, numpy as np, mpmath as mp
rng = np.random.default_rng(20261209)
LD = np.longdouble
assert np.finfo(LD).nmant >= 63

def qmul(w1, v1, w2, v2):  # batched: w (M,), v (M,3)
    return w1 * w2 - np.sum(v1 * v2, 1), w1[:, None] * v2 + w2[:, None] * v1 + np.cross(v1, v2)
def rescale(w, v):
    m = np.maximum(np.abs(w), np.max(np.abs(v), 1))
    _, ex = np.frexp(m.astype(np.float64))
    return np.ldexp(w, -ex), np.ldexp(v, -ex[:, None])
def Mq(w, v):  # batched M(w, g): (M,3,3)
    n = len(w); I = np.broadcast_to(np.eye(3, dtype=w.dtype), (n, 3, 3))
    K = np.zeros((n, 3, 3), w.dtype)
    K[:, 0, 1], K[:, 0, 2], K[:, 1, 0], K[:, 1, 2], K[:, 2, 0], K[:, 2, 1] = -v[:, 2], v[:, 1], v[:, 2], -v[:, 0], -v[:, 1], v[:, 0]
    return (w**2 - np.sum(v * v, 1))[:, None, None] * I + 2 * v[:, :, None] * v[:, None, :] + 2 * w[:, None, None] * K
def rodrigues(g):
    n = np.sqrt(np.sum(g * g, 1)); th = 2 * np.arctan(n); k = g / n[:, None]
    c, s = np.cos(th), np.sin(th)
    K = np.zeros((len(g), 3, 3))
    K[:, 0, 1], K[:, 0, 2], K[:, 1, 0], K[:, 1, 2], K[:, 2, 0], K[:, 2, 1] = -k[:, 2], k[:, 1], k[:, 2], -k[:, 0], -k[:, 1], k[:, 0]
    return np.eye(3) + s[:, None, None] * K + (1 - c)[:, None, None] * (K @ K)

BINS = {'home': (-4, -2.5), 'corner': (np.log10(0.3), np.log10(3)), 'horizon': (2.5, 4)}
def chain(N, Mc):
    w = np.ones(Mc); v = np.zeros((Mc, 3)); wl = np.ones(Mc, LD); vl = np.zeros((Mc, 3), LD)
    A = np.broadcast_to(np.eye(3), (Mc, 3, 3)).copy(); calls = 0
    for i in range(N):
        g = rng.standard_cauchy((Mc, 3)) / np.sqrt(3)
        w, v = qmul(w, v, np.ones(Mc), g)
        wl, vl = qmul(wl, vl, np.ones(Mc, LD), g.astype(LD))
        A = A @ rodrigues(g); calls += 3
        if i % 4 == 3: w, v = rescale(w, v); wl, vl = rescale(wl, vl)
    return w, v, wl, vl, A, calls

def run(N, per_bin):
    out = {}
    for name, (lo, hi) in BINS.items():
        w, v, wl, vl, A, calls = chain(N, per_bin)
        Ml = Mq(wl, vl)
        # target direction in the bin, then d0 = Ml^{-1} target = Ml^T target / scale (only direction matters)
        r = 10 ** rng.uniform(lo, hi, per_bin); ph = rng.uniform(0, 2 * np.pi, per_bin)
        tgt = np.stack([r * np.cos(ph), r * np.sin(ph), np.ones(per_bin)], 1).astype(LD)
        d0 = np.einsum('nji,nj->ni', Ml, tgt)
        d0 = (d0 / np.max(np.abs(d0), 1)[:, None]).astype(np.float64)
        xh = np.einsum('nij,nj->ni', Mq(w, v), d0)
        xa = np.einsum('nij,nj->ni', A, d0)
        xr = np.einsum('nij,nj->ni', Ml, d0.astype(LD))
        sl = lambda x: x[:, :2] / x[:, 2:3]
        sh, sa, sr = sl(xh), sl(xa), sl(xr)
        nr = np.sqrt(np.sum(sr**2, 1))
        eh = (np.sqrt(np.sum((sh - sr)**2, 1)) / nr).astype(float)
        ea = (np.sqrt(np.sum((sa - sr)**2, 1)) / nr).astype(float)
        out[name] = (np.median(eh), np.median(ea), float(np.median(nr)))
    return out, calls

# reference check against mpmath
mp.mp.dps = 60
def mp_check(N=1000, Mc=3):
    worst = 0
    for _ in range(Mc):
        gs = rng.standard_cauchy((N, 3)) / np.sqrt(3)
        w, v = mp.mpf(1), [mp.mpf(0)] * 3
        wl, vl = np.ones(1, LD), np.zeros((1, 3), LD)
        for k, g in enumerate(gs):
            gm = [mp.mpf(x) for x in g]
            w, v = (w - sum(a * b for a, b in zip(v, gm)),
                    [gm[0] + w * 0 + v[0] + v[1] * gm[2] - v[2] * gm[1] + (w - 1) * gm[0],
                     gm[1] + v[1] + v[2] * gm[0] - v[0] * gm[2] + (w - 1) * gm[1],
                     gm[2] + v[2] + v[0] * gm[1] - v[1] * gm[0] + (w - 1) * gm[2]])
            m = max(abs(w), *map(abs, v)); w, v = w / m, [x / m for x in v]
            wl, vl = qmul(wl, vl, np.ones(1, LD), g[None, :].astype(LD))
            if k % 4 == 3: wl, vl = rescale(wl, vl)
        qm = np.array([float(w)] + [float(x) for x in v]); ql = np.concatenate([wl, vl[0]]).astype(float)
        # compare as directions in 4-space
        qm_ = [w] + v; ql_ = [mp.mpf(repr(float(x))) for x in np.concatenate([wl, vl[0]])]
        nm = mp.sqrt(sum(x * x for x in qm_)); nl = mp.sqrt(sum(x * x for x in ql_))
        sgn = 1 if sum(a * b for a, b in zip(qm_, ql_)) > 0 else -1
        worst = max(worst, float(mp.sqrt(sum((a / nm - sgn * b / nl)**2 for a, b in zip(qm_, ql_)))))
    return worst
t0 = time.time()
print(f'reference check, the long double quaternion against mpmath 60 digits, N = 1000 (direction difference; float64 rounding of the reported long double included): {mp_check():.2e}')
print(f'\n{"N":>7} {"bin":>8} {"median |s|":>11} {"held err":>10} {"angle err":>10} {"angle/held":>10}')
y2 = True; ends = True
for N, Mc in ((10**3, 300), (10**4, 300), (10**5, 60), (10**6, 12)):
    if N == 10**6 and time.time() - t0 > 900: print('N = 10^6 skipped for time'); break
    out, calls = run(N, Mc)
    for name in BINS:
        eh, ea, nr = out[name]
        print(f'{N:>7} {name:>8} {nr:>11.3g} {eh:>10.2e} {ea:>10.2e} {ea/eh:>10.2f}')
        y2 &= 1 < ea / eh <= 10
    for k in (0, 1):
        ends &= out['home'][k] > out['corner'][k] and out['horizon'][k] > out['corner'][k]
    print(f'{"":>7} transcendental calls: held 0, angle {calls} (3N = {3*N}); square roots: angle {N}')
    sys.stdout.flush()
print('\nY2 the angle route worse in every bin, by a factor in (1, 10]:', 'not killed' if y2 else 'KILLED')
print('Y2 both worse at home and at the horizon than at the corner:', 'not killed' if ends else 'KILLED')
