"""DPC run 1: chaos on a measured double pendulum, by analogues (plans/dpc-plan.md).

Usage: python3 -I runs/dpc/dpc.py <folder holding DoubleDataFreeSwing_{1..4}_Dt_0_001.mat>
The method is the plan's, fixed before any trajectory was read.
"""
import math, sys
import numpy as np
import scipy.io as sio

FS = 1000                      # samples a second
WIN, SEP, FOLLOW = 20 * FS, 2 * FS, 3 * FS
STEP_REF = 10
LAG = 50                       # local slope over 50 ms

def load(folder, k):
    m = sio.loadmat(f'{folder}/DoubleDataFreeSwing_{k}_Dt_0_001.mat', squeeze_me=True)
    return np.column_stack([m['Theta1'], m['Theta2'], m['dTheta1'], m['dTheta2']]).astype(float)

def windows(X):
    th1 = X[:, 0] - np.median(X[:, 0])         # the rest angle taken as the run's median (late runs hang still)
    a = np.abs(th1)
    start = int(np.argmax(a > 0.5 * a.max()))
    return (start, start + WIN), (len(X) - WIN - FOLLOW, len(X) - FOLLOW)

def analogues(X, w):
    a, b = w
    S = X[a:b]
    scale = np.sqrt(np.mean(S ** 2, axis=0))
    Y = X / scale
    cand = np.arange(a, min(b, len(X) - FOLLOW))
    refs = cand[::STEP_REF]
    pairs = []
    C = Y[cand]
    for i in refs:
        d = np.sqrt(np.sum((C - Y[i]) ** 2, axis=1))
        d[np.abs(cand - i) <= SEP] = np.inf
        j = cand[int(np.argmin(d))]
        if i + FOLLOW >= len(X) or not np.isfinite(d.min()):
            continue
        pairs.append((i, j))
    curves = np.array([np.sqrt(np.sum((Y[i:i + FOLLOW] - Y[j:j + FOLLOW]) ** 2, axis=1)) for i, j in pairs])
    return curves

def rate(curves):
    L = np.mean(np.log(np.maximum(curves, 1e-12)), axis=0)
    s = (L[LAG:] - L[:-LAG]) / (LAG / FS)
    smax = s.max()
    ok = s >= 0.5 * smax
    best = None
    k = 0
    while k < len(ok):
        if ok[k]:
            e = k
            while e < len(ok) and ok[e]:
                e += 1
            if k <= int(0.3 * FS) and (best is None or e - k > best[1] - best[0]):
                best = (k, e)
            k = e
        else:
            k += 1
    t = np.arange(len(L)) / FS
    if best is None:              # no rising region starting within 0.3 s: the plain slope over the 3 s (stated
        lam = np.polyfit(t, L, 1)[0]  # in the runs as filling a gap the method left)
        return lam, 0.0, None, L
    k0, k1 = best[0], best[1] + LAG
    lam = np.polyfit(t[k0:k1], L[k0:k1], 1)[0]
    return lam, L[k1 - 1] - L[k0], (k0 / FS, k1 / FS), L

def main(folder):
    early, late, tp_all = [], [], []
    for k in (1, 2, 3, 4):
        X = load(folder, k)
        we, wl = windows(X)
        ce = analogues(X, we)
        cl = analogues(X, wl)
        le, rise, span, _ = rate(ce)
        ll, rise_l, span_l, _ = rate(cl)
        early.append(le); late.append(ll)
        print(f'run {k}: {len(X)} samples, early window from {we[0] / FS:.2f} s; pairs {len(ce)}, {len(cl)}')
        print(f'   early: lambda {le:.3f} /s over {span}, rise {rise:.2f};  late: lambda {ll:.3f} /s over {span_l}, '
              f'rise {rise_l:.2f}; median start distance early {np.median(ce[:, 0]):.4f}, late {np.median(cl[:, 0]):.4f}')
        for c in ce:
            d0 = c[0]
            if d0 < 0.05:
                hit = np.nonzero(c > 0.5)[0]
                tp_all.append((math.log2(0.5 / d0), hit[0] / FS if len(hit) else None))
    lam = float(np.mean(early))
    print(f'\nP1: every early rise >= 2 and lambda > 0 (see above)')
    print(f'P2: lambda_early {", ".join(f"{x:.3f}" for x in early)}; max/min {max(early) / min(early):.3f}:',
          'not killed' if max(early) / min(early) <= 1.5 else 'KILLED')
    p3 = all(l < 0.25 * e for l, e in zip(late, early))
    print(f'P3: lambda_late {", ".join(f"{x:.3f}" for x in late)}:', 'not killed' if p3 else 'KILLED')
    got = [(b, t) for b, t in tp_all if t is not None]
    print(f'\ndigits: {len(tp_all)} close pairs, {len(got)} parted within 3 s')
    bins = {}
    for b, t in got:
        bins.setdefault(math.floor(b * 2) / 2, []).append(t)
    rows = sorted((c + 0.25, float(np.median(v)), len(v)) for c, v in bins.items() if len(v) >= 20)
    for c, m, n in rows:
        print(f'   bits {c:5.2f}: n {n:4d}, median t_p {m:.3f} s')
    xs = np.array([r[0] for r in rows]); ys = np.array([r[1] for r in rows])
    if len(rows) >= 2:
        sl, ic = np.polyfit(xs, ys, 1)
        pred = math.log(2) / lam
        print(f'slope {sl:.4f} s a bit against ln2/lambda {pred:.4f} (ratio {sl / pred:.3f}); intercept {ic:.3f} s')
        print('P4:', 'not killed' if abs(sl / pred - 1) <= 0.3 else 'KILLED')
        fit = sl * xs + ic
        dev = np.abs(ys - fit) / fit
        span = xs.max() - xs.min() + 0.5
        print(f'P5: worst bin off the line {dev.max() * 100:.1f}%, span {span:.1f} bits:',
              'not killed' if dev.max() <= 0.25 and span >= 3 else 'KILLED')

if __name__ == '__main__':
    main(sys.argv[1])
