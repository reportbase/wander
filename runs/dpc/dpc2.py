"""DPC run 2: the triple pendulum's free swings (plans/dpc-plan.md, "Run 2, planned").

Usage: python3 -I runs/dpc/dpc2.py <folder holding TripleDataFreeSwing_{1,2,3}_Dt_0_0001.mat>
"""
import math, sys
import numpy as np
import scipy.io as sio

FS = 1000
WIN, SEP, FOLLOW = 10 * FS, 2 * FS, 3 * FS
STEP_REF, SKIP = 10, int(0.2 * FS)

def load(folder, k):
    m = sio.loadmat(f'{folder}/TripleDataFreeSwing_{k}_Dt_0_0001.mat', squeeze_me=True)
    X = np.column_stack([m[n] for n in ('Theta1', 'Theta2', 'Theta3', 'dTheta1', 'dTheta2', 'dTheta3')])
    return X[::10].astype(float)

def start_of(X):
    a = np.abs(X[:, 0] - np.median(X[:, 0]))
    return int(np.argmax(a > 0.5 * a.max()))

def curves_of(X, a, b, rng):
    scale = np.sqrt(np.mean((X[a:b] - X[a:b].mean(axis=0)) ** 2, axis=0))
    Y = X / scale
    cand = np.arange(a, min(b, len(X) - FOLLOW))
    C = Y[cand]
    out = []
    for i in cand[::STEP_REF]:
        d = np.sqrt(np.sum((C - Y[i]) ** 2, axis=1))
        d[np.abs(cand - i) <= SEP] = np.inf
        d[d == 0] = np.inf
        m = int(np.argmin(d))
        if not np.isfinite(d[m]):
            continue
        j = cand[m]
        out.append(np.sqrt(np.sum((Y[i:i + FOLLOW] - Y[j:j + FOLLOW]) ** 2, axis=1)))
    P = rng.integers(a, b, size=(20000, 2))
    Lsat = float(np.mean(np.log(np.maximum(np.sqrt(np.sum((Y[P[:, 0]] - Y[P[:, 1]]) ** 2, axis=1)), 1e-12))))
    return np.array(out), Lsat

def rate(curves, Lsat):
    L = np.mean(np.log(curves), axis=0)
    t = np.arange(len(L)) / FS
    reach = np.nonzero(L[SKIP:] >= Lsat - 1)[0]
    end = SKIP + (int(reach[0]) if len(reach) else len(L) - SKIP)
    if end - SKIP < int(0.5 * FS):
        return None, L, (SKIP / FS, end / FS), None
    tt, LL = t[SKIP:end], L[SKIP:end]
    p = np.polyfit(tt, LL, 1)
    q = np.polyfit(np.log(tt), LL, 1)
    rms_t = float(np.sqrt(np.mean((LL - np.polyval(p, tt)) ** 2)))
    rms_l = float(np.sqrt(np.mean((LL - np.polyval(q, np.log(tt))) ** 2)))
    return float(p[0]), L, (SKIP / FS, end / FS), (LL[-1] - LL[0], rms_t, rms_l)

def main(folder):
    rng = np.random.default_rng(20261202)
    early, mid, tp, q1 = [], [], [], True
    for k in (1, 2, 3):
        X = load(folder, k)
        s = start_of(X)
        ce, Ls = curves_of(X, s, s + WIN, rng)
        lam, L, span, info = rate(ce, Ls)
        cm, Lm = curves_of(X, s + 30 * FS, s + 40 * FS, rng)
        lm, _, span_m, info_m = rate(cm, Lm)
        d0m = float(np.median(cm[:, 0])) if len(cm) else 0.0
        a = np.abs(X[:, 0] - np.median(X[:, 0]))
        print(f'run {k}: start {s / FS:.2f} s; max|th1| first 10 s {a[s:s + WIN].max():.2f}, 30-40 s '
              f'{a[s + 30 * FS:s + 40 * FS].max():.2f} rad; pairs {len(ce)}, {len(cm)}')
        print(f'   early: Lsat {Ls:.2f}, span {span}, lambda {lam}, (rise, rms t, rms ln t) {info}, '
              f'median d0 {np.median(ce[:, 0]):.4f}')
        print(f'   middle: Lsat {Lm:.2f}, span {span_m}, lambda {lm}, {info_m}, median d0 {d0m:.4f}')
        print('   early L at 0,.2,.5,1,1.5,2,3 s:', [round(float(L[min(int(x * FS), FOLLOW - 1)]), 2)
                                                     for x in (0, .2, .5, 1, 1.5, 2, 3)])
        if lam is None or info[0] < 1.5 or info[1] >= info[2]:
            q1 = False
        early.append(lam); mid.append((lm, d0m))
        D = math.exp(Ls - 1)
        for c in ce:
            if c[0] < D / 8:
                hit = np.nonzero(c > D)[0]
                if len(hit):
                    tp.append((math.log2(D / c[0]), hit[0] / FS))
    print('\nQ1:', 'not killed' if q1 else 'KILLED')
    ok = [e for e in early if e]
    if len(ok) == 3:
        r = max(ok) / min(ok)
        print(f'Q2: {[round(e, 3) for e in ok]}, max/min {r:.3f}:', 'not killed' if r <= 1.5 else 'KILLED')
    else:
        print('Q2: KILLED (a run has no early rate)')
    q3 = []
    for e, (m, d0) in zip(early, mid):
        if m is None or d0 < 1e-3:
            q3.append('void')
        else:
            q3.append('ok' if e and m < 0.5 * e else 'killed')
    print('Q3 by run:', q3, '->', 'KILLED' if 'killed' in q3 else ('void' if all(x == 'void' for x in q3) else 'not killed'))
    if not ok:
        return
    lam = float(np.mean(ok))
    bins = {}
    for b, t in tp:
        bins.setdefault(math.floor(b * 2) / 2, []).append(t)
    rows = sorted((c + 0.25, float(np.median(v)), len(v)) for c, v in bins.items() if len(v) >= 10)
    print(f'\ndigits: {len(tp)} pairs parted')
    for c, m, n in rows:
        print(f'   bits {c:5.2f}: n {n:4d}, median t_p {m:.3f} s')
    if len(rows) < 2:
        print('Q4, Q5: KILLED (fewer than two bins)')
        return
    xs = np.array([r[0] for r in rows]); ys = np.array([r[1] for r in rows])
    sl, ic = np.polyfit(xs, ys, 1)
    pred = math.log(2) / lam
    print(f'slope {sl:.4f} s a bit, ln2/lambda {pred:.4f}, ratio {sl / pred:.3f}')
    print('Q4:', 'not killed' if abs(sl / pred - 1) <= 0.3 else 'KILLED')
    fit = sl * xs + ic
    dev = float(np.max(np.abs(ys - fit) / fit)); span = float(xs.max() - xs.min() + 0.5)
    print(f'Q5: worst {dev * 100:.1f}%, span {span:.1f} bits:', 'not killed' if dev <= 0.25 and span >= 2 else 'KILLED')

if __name__ == '__main__':
    main(sys.argv[1])
